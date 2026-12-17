# Week 3 — ROS Noetic 实验复现指南

陈虹宇 · Team 3 · 2025020037

- [实验报告（craft）](team3_陈虹宇_week3_craft.md)
- [原始 ROSbag](bags/week3_car_run.bag)
- [材料来源与录包校验](SUBMISSION_STATUS.md)

本指南针对 Ubuntu 20.04.6 LTS / ROS 1 Noetic。报告中的原实验使用了 `~/catkin_ws`；本指南新建独立工作空间，避免 Week2 和 Week3 的 `beginner_tutorials` 同名冲突。提交的代码和配置为整理重建副本，以下命令按当前仓库文件配置编写，尚未在干净 ROS/Gazebo 环境中实机验收；各处标注的预期输出不代表已经重新实测。

## 1. 安装或检查依赖

确保已按实验室要求安装 Ubuntu 20.04、ROS Noetic 和可用的 ROS APT 软件源。打开终端：

```bash
source /opt/ros/noetic/setup.bash
rosversion -d
sudo apt update
sudo apt install git graphviz ros-noetic-catkin \
  ros-noetic-message-generation ros-noetic-message-runtime \
  ros-noetic-geometry-msgs ros-noetic-std-msgs ros-noetic-rospy \
  ros-noetic-turtlesim ros-noetic-tf ros-noetic-tf2-ros \
  ros-noetic-tf2-tools ros-noetic-rviz ros-noetic-gazebo-ros-pkgs \
  ros-noetic-gazebo-plugins ros-noetic-teleop-twist-keyboard ros-noetic-rosbag
```

如果依赖已安装，可直接检查：

```bash
rosversion -d
rospack find tf2_tools
command -v dot
rospack find rviz
rospack find gazebo_ros
rospack find gazebo_plugins
rospack find teleop_twist_keyboard
```

预期 ROS 发行版为 `noetic`，工具检查能返回对应路径。

## 2. 从 GitHub 建立独立 Catkin 工作空间

使用新终端，不加载 Week2 的 `devel/setup.bash`。下列脚本只创建新目录；如果目标目录已存在，会停止，不会删除或覆盖旧工作空间。如已有同名目录，请选用新的目录名并相应修改后文路径。

```bash
(
  set -e
  source /opt/ros/noetic/setup.bash
  repo="$HOME/biuh-week3-review"
  ws="$HOME/week3_catkin_ws"
  test ! -e "$repo" || { echo "仓库目录已存在，请使用新路径"; exit 1; }
  test ! -e "$ws" || { echo "工作空间已存在，请使用新路径"; exit 1; }

  git clone https://github.com/hongyuchen039-oss/---3-2025020037.git "$repo"
  mkdir -p "$ws/src"
  cp -a "$repo/Week3" "$ws/src/beginner_tutorials"
  chmod +x "$ws"/src/beginner_tutorials/scripts/*.py
  cd "$ws"
  catkin_make
)
```

构建成功后执行：

```bash
source /opt/ros/noetic/setup.bash
source ~/week3_catkin_ws/devel/setup.bash
rospack find beginner_tutorials
rossrv show beginner_tutorials/AddTwoInts
```

预期包路径为 `~/week3_catkin_ws/src/beginner_tutorials`（终端会显示绝对路径），服务字段为 `int64 a`、`int64 b` 和 `int64 sum`。若仍指向 Week2，检查 `ROS_PACKAGE_PATH` 与终端自动加载的工作空间，先解决包路径再继续。

下文**每个新开的终端**都先执行：

```bash
source /opt/ros/noetic/setup.bash
source ~/week3_catkin_ws/devel/setup.bash
```

## 3. 任务 1：Service

终端 A 启动 ROS Master，并在本次全部实验中保持运行：

```bash
roscore
```

终端 B 设置系统时间并启动服务端：

```bash
rosparam set /use_sim_time false
rosrun beginner_tutorials add_two_ints_server.py
```

终端 C：

```bash
rosrun beginner_tutorials add_two_ints_client.py 12 8
rosservice call /add_two_ints "{a: 15, b: 25}"
rosservice info /add_two_ints
```

预期服务端输出 `Ready to add two integers.`，客户端输出 `12 + 8 = 20`，另一组调用返回 `sum: 40`。

完成后在终端 B 按 Ctrl+C 停止服务端，保留终端 A 的 ROS Master。

## 4. 任务 2：动态 TF 与静态 TF

确保没有 Gazebo 或 rosbag 正在发布 `/clock`，使用系统时间：

```bash
rosparam set /use_sim_time false
```

每条命令分别在独立终端持续运行，先启动单个 Turtlesim，再启动键盘节点以及动态、静态 TF 发布节点：

```bash
# 终端 B
rosrun turtlesim turtlesim_node
```

```bash
# 终端 C
rosrun turtlesim turtle_teleop_key
```

```bash
# 终端 D
rosrun beginner_tutorials pose_to_tf.py
```

```bash
# 终端 E
rosrun beginner_tutorials static_sensor_tf.py
```

等待动态 TF 节点打印初始原点之后，在另一终端检查初始平移：

```bash
rosrun tf tf_echo odom base_link
```

若第一帧是默认 Turtlesim 位姿，当前脚本的初始平移预期接近 `[0, 0, 0]`。确认后停止查询或另开终端，移动小乌龟：

```bash
rosservice call /turtle1/teleport_absolute "{x: 6.0, y: 6.0, theta: 0.5}"
```

在查询终端依次核对（每次 Ctrl+C 后再执行下一条）：

```bash
rosrun tf tf_echo odom base_link
rosrun tf tf_echo odom camera_optical_frame
rosrun tf tf_echo base_link camera_link
rosrun tf tf_echo base_link laser
rosrun tf tf_echo base_link imu_link
rosrun tf tf_echo camera_link camera_optical_frame
```

若初始 X、Y 约为 5.544，移动后车体平移应接近 `[0.456, 0.456, 0]`，偏航角约为 28.648°；相机安装平移相对车体始终为 `[0.20, 0, 0.30]`。这些是提交版代码的预期值，需保存实际读数。不要用早期绝对坐标截图代替相对坐标复测。

在新建的输出目录生成原始 TF 树 PDF，以免覆盖仓库中的原始记录：

```bash
cd "$(mktemp -d "$HOME/week3-frames.XXXXXX")"
rosrun tf2_tools view_frames.py
ls -l frames.pdf
```

预期树结构为 `odom → base_link`，车体下面有 `laser`、`imu_link`、`camera_link`，相机安装坐标系下面有 `camera_optical_frame`。核对结果无误后可将新 PDF 替换仓库展示件，并更新报告相应说明。

## 5. 任务 3：RViz 参考系对比

保持任务 2 的 TF 节点运行，另开终端：

```bash
rosrun rviz rviz
```

1. 设 Global Options → Fixed Frame 为 `odom`，添加 TF，再添加 Axes，将 Reference Frame 设为 `camera_link`。
2. 在键盘控制终端移动、转动乌龟，观察机器人和相机相对 `odom` 的变化。
3. 在同一棵 TF 树中，将 Fixed Frame 改为 `base_link`，比较相机相对车体的显示位置。
4. 分别截图，确认两种 Fixed Frame、车体与相机坐标轴均清晰可辨。

预期相机相对车体的固定安装外参不变。现有报告的任务 3 对比图仍需补齐，勿将 Gazebo 里程计阶段的截图视作同场景的任务 3 证据。

## 6. 任务 4：Gazebo 四轮车

结束任务 2 和任务 3 的 Turtlesim、键盘、动态 TF、静态 TF、RViz 进程，保留终端 A。避免 Turtlesim 和 Gazebo 同时发布 `odom → base_link`。

终端 B：

```bash
roslaunch beginner_tutorials spawn_week3_car.launch
```

预期 Gazebo 加载 `week3.world` 并生成 `week3_car`，仿真未暂停。终端 C 检查运行状态：

```bash
rosnode list
rostopic list
rosparam get /use_sim_time
rostopic echo -n 1 /clock
```

预期 `/use_sim_time` 为 true，`/clock` 随仿真运行更新。终端 D 可启动键盘控制：

```bash
rosrun teleop_twist_keyboard teleop_twist_keyboard.py
```

### 6.1 运动方向专项复测

原始 bag 的稳定直行片段显示正向指令与负向里程计速度符号不一致，转向也存在符号偏差。下列是诊断步骤，不代表已经修复。

先在终端 D 结束键盘节点，防止两个节点同时发布控制指令。另开终端持续观察：

```bash
rostopic echo /odom
```

并在另一终端使用 `rosrun tf tf_echo odom base_link` 对照车体位姿。每次只运行以下一个测试命令，观察几秒后按 Ctrl+C，并执行停车命令再开始下一项。

```bash
# 纯正向直行
rostopic pub -r 10 /cmd_vel geometry_msgs/Twist \
  '{linear: {x: 0.5, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

```bash
# 正角速度转向
rostopic pub -r 10 /cmd_vel geometry_msgs/Twist \
  '{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.0}}'
```

```bash
# 负角速度转向
rostopic pub -r 10 /cmd_vel geometry_msgs/Twist \
  '{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -1.0}}'
```

```bash
# 每次测试之间发送停车指令
rostopic pub -1 /cmd_vel geometry_msgs/Twist \
  '{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

按 ROS 的车体前向与偏航角约定，稳定纯正向直行时 `/odom.twist.twist.linear.x` 应为正，正、负转向的 `angular.z` 应分别为正、负。对照 Gazebo 实际位姿以及 `odom → base_link`，检查 [URDF](urdf/week3_car.urdf) 的四个关节轴向、左右轮映射与车体坐标系；若仍有偏差，先定位原因再修改配置。不得只通过改写报告或数据符号来消除异常。

### 6.2 录制（如需重新验证）

在完成方向专项复测后，恢复单个键盘控制进程。如果需要新录包，使用新建目录保存，不覆盖原始录包：

```bash
record_dir="$(mktemp -d "$HOME/week3-bag.XXXXXX")"
cd "$record_dir"
rosbag record -O week3_car_retest.bag /clock /cmd_vel /odom /tf /tf_static
```

发布直行、转向和停车指令，按 Ctrl+C 结束录制，用 `rosbag info week3_car_retest.bag` 检查。只有在实际发布静态 TF 时，才期待 `/tf_static` 中存在消息。

## 7. 关闭 Gazebo 后回放原始 bag

结束 Gazebo Launch、键盘控制与本次其他位姿/TF 发布进程，保留 ROS Master。回放使用仓库原始录包，无需重新生成数据。

```bash
cd ~/biuh-week3-review/Week3
rosbag info bags/week3_car_run.bag
rosparam set /use_sim_time true
```

原始录包预期为 108,659 条消息，包含 `/clock`、`/cmd_vel`、`/odom`、`/tf` 四个有效话题。

在新终端启动 RViz：

```bash
rosrun rviz rviz
```

设置 Fixed Frame 为 `odom`，添加 TF 和 Odometry（Topic：`/odom`），Keep 可先使用 100。随后在回放终端：

```bash
cd ~/biuh-week3-review/Week3
rosbag play --clock --pause bags/week3_car_run.bag --topics /odom /tf
```

按空格开始。以上限定话题，仅回放里程计及动态 TF，`--clock` 根据 bag 的时间轴生成回放时钟，避免同时重放原始 `/clock`；回放数据中的 TF 只有 `odom → base_link`，证据范围为车体轨迹，不是完整传感器 TF 树。回放结束后若继续使用 Turtlesim，记得恢复 `rosparam set /use_sim_time false`。

## 8. 复测结果记录

| 检查项 | 目前材料状态 |
| --- | --- |
| Service 请求/响应 | 有原实验截图；当前仓库代码尚未重新构建运行 |
| 相对原点动态 TF | 旧截图为绝对坐标读数；当前脚本的相对读数待实测 |
| 静态 TF 与 TF 树 | 有原实验树截图；仓库 PDF 为截图展示件 |
| 同场景 RViz 参考系对比 | 有部分截图；需补任务 3 的 Axes 与 base_link 参考系图 |
| Gazebo 驱动 | 原实验模型可运动；录包复核发现速度方向符号不一致，待定位 |
| ROSbag | 原始二进制录包已提交；消息统计已核对，车体轨迹原实验有回放截图 |
| 独立工作空间 | 本指南提供完整流程，尚未实机验收 |

保留原实验材料，不用推算数据或重新生成的截图冒充原始实验结果。
