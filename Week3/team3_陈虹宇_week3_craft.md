**GitHub 仓库地址：** [BIUH-Internship-Group3](https://github.com/hongyuchen039-oss/BIUH-Internship-Group3)

# Week3 实验报告

| 基本信息 | 内容 |
| --- | --- |
| 姓名 | 陈虹宇 |
| 学号 | 2025020037 |
| 小组 | Team 3 |
| 实验日期 | 2026 年 12 月 13—14 日 |
| 实验环境 | Ubuntu 20.04.6 LTS / ROS 1 Noetic |
| 实验主题 | ROS Service、TF 坐标变换、RViz 可视化与 Gazebo 四轮小车仿真 |

---

## 1. 实验任务与环境

### 1.1 实验目标

本周在 Week 2 已配置的 Ubuntu 20.04 与 ROS 1 Noetic 环境中继续开展 ROS 实训，主要围绕以下内容进行：

1. 在 `beginner_tutorials` 功能包中定义两整数求和服务，编写 Python 服务端和客户端，完成请求与响应。
2. 使用 Turtlesim 的位姿信息发布动态 TF，并为激光雷达、IMU 和相机建立静态 TF，生成 TF 树。
3. 在 RViz 中加载 TF 显示，以 `odom` 为 Fixed Frame 观察车体和传感器坐标系。
4. 使用 Gazebo Classic 创建四轮小车模型，接入键盘控制插件，观察 `/cmd_vel`、`/odom` 和 `/clock` 等话题，并完成 ROSbag 录制与 RViz 回放。

本周实验不是一次性完成的。实际操作中，我先后遇到过 ROS Master 未启动、Catkin 脚本安装配置遗漏、RViz Fixed Frame 不匹配、Gazebo 世界文件路径错误以及 Gazebo 进程端口冲突等问题。处理时没有直接重装环境，而是先检查终端输出、节点列表、话题列表和日志，再逐项调整配置并重新运行。报告保留这些实际排查过程，同时以最终成功运行的结果作为本周成果。

### 1.2 实验环境

| 项目 | 实际环境 |
| --- | --- |
| 操作系统 | Ubuntu 20.04.6 LTS |
| ROS 发行版 | ROS 1 Noetic |
| ROS 通信组件 | `ros_comm 1.17.4` |
| Python | Python 3.8.10 |
| Catkin 工作空间 | `~/catkin_ws` |
| ROS 功能包 | `beginner_tutorials` |
| RViz | 1.14.26 |
| Gazebo | Gazebo Classic 11.15.1 |
| Gazebo 驱动插件 | `gazebo_ros_skid_steer_drive` |

进入实操终端后加载 ROS 与 Catkin 环境：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash

rosversion -d
rospack find beginner_tutorials
```

终端确认 ROS 发行版为 `noetic`，并能定位到 `beginner_tutorials` 功能包。

![ROS 环境与工具检查](images/00_ros_environment_tool_check.webp)

*图 1　ROS Noetic、Turtlesim、TF、TF2 与键盘控制相关工具的路径检查。*

---

## 2. 任务 1：Python 服务端与客户端

### 2.1 定义 AddTwoInts 服务接口

在 `beginner_tutorials` 中创建 `srv/AddTwoInts.srv`，服务请求包含两个整数 `a`、`b`，响应返回整数 `sum`：

```text
int64 a
int64 b
---
int64 sum
```

其中 `---` 用于分隔请求字段与响应字段。服务端接收请求后执行加法运算，并将结果写入响应。

### 2.2 配置 Catkin 并编写 Python 节点

创建以下文件：

- `srv/AddTwoInts.srv`
- `scripts/add_two_ints_server.py`
- `scripts/add_two_ints_client.py`

同时修改 `CMakeLists.txt` 和 `package.xml`，加入服务生成所需的依赖，并在 `CMakeLists.txt` 中配置 `add_service_files()`、`generate_messages()`、`catkin_package()` 及 Python 脚本安装规则。

在工作空间中重新构建：

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

构建输出中出现 `beginner_tutorials_generate_messages_py` 等消息生成目标，说明 Catkin 已生成相应的服务类型。

![CMakeLists.txt 中的 Python 节点安装配置](images/04_cmake_service_scripts.webp)

*图 2　将服务端和客户端脚本加入 Catkin 的 Python 节点安装列表。*

### 2.3 启动服务端并测试客户端

先启动 ROS Master，再启动服务端：

```bash
# 终端 A
roscore

# 终端 B
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash
rosrun beginner_tutorials add_two_ints_server.py
```

服务端启动后输出：

```text
Ready to add two integers.
```

再打开客户端终端：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash

rosrun beginner_tutorials add_two_ints_client.py 12 8
```

客户端输出 `12 + 8 = 20`。随后通过 `rosservice call` 进行额外测试：

```bash
rosservice call /add_two_ints "{a: 15, b: 25}"
rosservice call /add_two_ints "{a: 100, b: 200}"
```

返回结果分别为 `40` 和 `300`。使用 `rosservice info /add_two_ints` 检查服务信息，显示服务节点为 `/add_two_ints_server`，服务类型为 `beginner_tutorials/AddTwoInts`，请求参数为 `a b`。

![AddTwoInts 服务端运行结果](images/01_add_two_ints_server.webp)

*图 3　服务端启动并记录收到的 `12 + 8 = 20` 请求。*

![AddTwoInts 客户端运行结果](images/02_add_two_ints_client.webp)

*图 4　客户端发送两个整数并收到服务端返回的求和结果。*

![AddTwoInts 多组服务调用](images/03_add_two_ints_service_calls.webp)

*图 5　通过 `rosservice call` 完成 15+25 和 100+200 两组额外测试。*

### 2.4 服务通信机制

本次实验中，客户端负责发出请求，服务端负责执行计算并返回响应。与持续发布消息的 Topic 不同，Service 采用一次请求对应一次响应的交互方式。`.srv` 文件统一规定了双方使用的数据结构，Catkin 构建后生成 Python 可调用的服务类型。

---

## 3. 任务 2：动态 TF 与传感器静态 TF

### 3.1 发布动态 TF：`odom → base_link`

在 `scripts/pose_to_tf.py` 中订阅 Turtlesim 的 `/turtle1/pose`，读取小乌龟的平面位置和偏航角，并使用 `tf.TransformBroadcaster` 发布动态变换。

程序的主要处理过程：

1. 订阅 `/turtle1/pose`，接收小乌龟位姿。
2. 记录第一帧位置，作为 `odom` 坐标系下的初始原点。
3. 将后续位置转换为相对初始位置的平移量。
4. 将偏航角 `theta` 转换为四元数。
5. 使用当前 ROS 时间戳发布 `odom → base_link`。

![动态 TF 程序](images/05_pose_to_tf_script.webp)

*图 6　`pose_to_tf.py` 订阅 Turtlesim 位姿，并发布车体动态 TF。*

### 3.2 发布传感器静态 TF

在 `scripts/static_sensor_tf.py` 中使用 `tf2_ros.StaticTransformBroadcaster` 发布传感器相对车体的安装变换。实际配置如下：

| 父坐标系 | 子坐标系 | 平移 X (m) | 平移 Y (m) | 平移 Z (m) |
| --- | --- | ---: | ---: | ---: |
| `base_link` | `laser` | 0.15 | 0.00 | 0.20 |
| `base_link` | `imu_link` | 0.00 | 0.00 | 0.10 |
| `base_link` | `camera_link` | 0.20 | 0.00 | 0.30 |
| `camera_link` | `camera_optical_frame` | 0.00 | 0.00 | 0.00 |

相机光学坐标系按照 REP 103 设置旋转关系。光学坐标系的轴向约定为：X 轴向右、Y 轴向下、Z 轴向前。相机安装坐标系 `camera_link` 与车体保持固定安装关系，`camera_optical_frame` 则用于表达相机光学坐标轴方向。

![静态传感器 TF 程序](images/06_static_sensor_tf_script.webp)

*图 7　静态 TF 程序中配置雷达、IMU、相机和相机光学坐标系的安装关系。*

![TF 程序检查与相机光学坐标系](images/07_tf_scripts_check_and_optical_frame.webp)

*图 8　对动态和静态 TF 脚本进行 Python 语法检查，并核对相机光学坐标系设置。*

### 3.3 TF 运行与坐标变换检查

启动 ROS Master、Turtlesim、键盘控制节点以及动态和静态 TF 发布程序后，使用 `tf_echo` 检查坐标变换：

```bash
rosrun tf tf_echo odom base_link
```

在前期动态 TF 测试中，初始读数显示小乌龟位姿约为 `[5.544, 5.544, 0.000]`。通过 Turtlesim 的绝对位姿服务将小乌龟移动至 `(6.0, 6.0)`、偏航角设为 `0.5 rad` 后，`tf_echo` 读到平移 `[6.000, 6.000, 0.000]`，偏航角约为 `28.648°`。

![动态 TF 初始位姿读数](images/08_tf_echo_initial_pose.webp)

*图 9　使用 `tf_echo` 读取 `odom` 到 `base_link` 的位姿。*

![小乌龟移动后的 TF 读数](images/09_tf_echo_after_turtle_move.webp)

*图 10　小乌龟改变位置和方向后，TF 读数随之变化。*

### 3.4 生成 TF 树

使用 `view_frames.py` 检查坐标树连接关系，并生成 `frames.pdf`。生成的 TF 树显示：

```text
odom
└── base_link
    ├── laser
    ├── imu_link
    └── camera_link
        └── camera_optical_frame
```

其中 `odom → base_link` 由动态 TF 节点发布，传感器安装关系由静态 TF 节点发布。各传感器坐标系均通过父子关系连接到车体坐标系。

![view_frames 生成的 TF 树](images/10_view_frames_tree.webp)

*图 11　`view_frames.py` 生成的 TF 树结构，显示 odom、base_link 与传感器坐标系之间的连接关系。*

---

## 4. 任务 3：RViz 坐标系可视化

启动 RViz：

```bash
rosrun rviz rviz
```

在 Global Options 中将 `Fixed Frame` 设置为 `odom`，添加 `TF` 显示项。RViz 中能够看到 `base_link`、`laser`、`imu_link`、`camera_link` 和 `camera_optical_frame` 等坐标系及其坐标轴。

在同一运行环境中保留 Turtlesim 和 TF 发布节点，可以将小乌龟的运动与 RViz 中的坐标系显示结合观察。RViz 左侧 Global Status 中 Fixed Frame 状态显示为 `OK`。

![RViz 中以 odom 为 Fixed Frame 的 TF 显示](images/11_rviz_fixed_frame_odom.webp)

*图 12　RViz 以 `odom` 为 Fixed Frame，显示车体及传感器 TF 坐标轴。*

在观察过程中，我也尝试将 Fixed Frame 切换为 `base_link`。两种设置的区别在于观察数据所采用的公共参考系不同：以 `odom` 为基准时，可以观察车体相对里程计坐标系的运动；以 `base_link` 为基准时，则以车体本身作为观察基准。传感器相对 `base_link` 的安装变换由静态 TF 发布，因此切换 Fixed Frame 不会改变相机相对车体的实际安装位姿，只会改变 RViz 中数据的表达基准。

---

## 5. 任务 4：Gazebo 四轮小车建模与键盘控制

### 5.1 创建并保存 Gazebo 世界文件

进入 `beginner_tutorials` 功能包，创建 `worlds/` 目录，并准备 `worlds/week3.world`。

最初尝试从 ROS 安装目录复制 `empty.world`，但指定路径下没有找到该文件，复制命令返回 `No such file or directory`。随后直接创建 SDF 世界文件，使用 `sun` 和 `ground_plane` 两个模型组成基础场景，并保存为 `week3.world`。

![week3.world 世界文件](images/13_week3_world_file.webp)

*图 13　创建 `week3.world`，在 SDF 世界中加入 sun 和 ground_plane。*

### 5.2 编写四轮小车 URDF

创建 `urdf/week3_car.urdf`，定义四轮小车模型，包含：

- 一个车体底盘 `base_link`；
- 左前、右前、左后、右后四个车轮；
- 四个车轮关节；
- 车体和车轮的可视与碰撞几何；
- 质量和惯性属性；
- `gazebo_ros_skid_steer_drive` 驱动插件。

使用 Python XML 解析程序检查 URDF：

```bash
python3 - <<'PY'
import xml.etree.ElementTree as ET

p = "urdf/week3_car.urdf"
root = ET.parse(p).getroot()

print("Robot:", root.attrib["name"])
print("Links:", len(root.findall("link")))
print("Joints:", len(root.findall("joint")))
print("Gazebo plugin:", root.find("gazebo/plugin").attrib["filename"])
print("URDF XML check: PASSED")
PY
```

实际检查结果：

```text
Robot: week3_car
Links: 5
Joints: 4
Gazebo plugin: libgazebo_ros_skid_steer_drive.so
URDF XML check: PASSED
```

![URDF XML 检查结果](images/14_urdf_xml_validation.webp)

*图 14　URDF 文件通过 XML 解析检查，识别出 5 个 Link、4 个 Joint 和四轮驱动插件。*

### 5.3 编写 Launch 文件并生成小车

创建 `launch/spawn_week3_car.launch`，在 Launch 文件中完成以下操作：

1. 通过 `gazebo_ros/launch/empty_world.launch` 启动 Gazebo，并加载 `worlds/week3.world`。
2. 将 `urdf/week3_car.urdf` 加载到 `robot_description` 参数。
3. 使用 `gazebo_ros` 的 `spawn_model` 节点将小车模型放入 Gazebo 世界。

使用 Python XML 解析器检查 Launch 文件，输出 `Launch XML check: PASSED`。随后执行：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash

roslaunch beginner_tutorials spawn_week3_car.launch
```

Gazebo 日志显示：

```text
Spawn status: SpawnModel: Successfully spawned entity
```

说明模型已成功生成。

![Launch XML 检查与模型生成](images/15_launch_validation_and_spawn.webp)

*图 15　Launch 文件通过 XML 检查，Gazebo 成功生成 week3_car 实体。*

### 5.4 检查 Gazebo 运行节点与仿真时钟

Gazebo 启动后使用：

```bash
rosnode list
rostopic list
rostopic echo -n 1 /clock
```

节点列表中出现 `/gazebo`、`/gazebo_gui` 和 `/rosout`。话题列表中包含 `/clock`、`/gazebo/link_states`、`/gazebo/model_states` 等。读取 `/clock` 后获得仿真时间，例如：

```text
clock:
  secs: 76
  nsecs: 982000000
```

说明 Gazebo 仿真时钟正在发布。

![Gazebo 话题与仿真时钟](images/12_gazebo_clock_topics.webp)

*图 16　查看 Gazebo 相关话题并读取 `/clock`。*

### 5.5 键盘控制小车

在 Gazebo 启动并加载四轮驱动插件后，运行键盘控制节点：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash

rosrun teleop_twist_keyboard teleop_twist_keyboard.py
```

键盘控制节点读取按键并发布 `geometry_msgs/Twist` 速度指令。通过键盘控制小车前进、转向和停止，并在 Gazebo 窗口中观察小车的实际运动。

使用以下命令查看控制指令：

```bash
rostopic echo /cmd_vel
```

转向测试中，`linear.x` 为 `0.0`，`angular.z` 分别出现 `+1.0` 和 `-1.0`，对应两个相反方向的原地转向指令。

![Gazebo 小车与键盘控制](images/19_gazebo_vehicle_keyboard_control.webp)

*图 17　Gazebo 世界中生成四轮小车，键盘控制节点保持运行。*

![左右转向的 cmd_vel 数据](images/22_cmd_vel_turning_directions.webp)

*图 18　`/cmd_vel` 中出现正、负角速度指令，完成两个方向的转向指令测试。*

### 5.6 检查 `/odom` 里程计

使用：

```bash
rostopic echo -n 3 /odom
```

读取里程计数据。消息中：

- `header.frame_id` 为 `odom`；
- `child_frame_id` 为 `base_link`；
- `pose` 记录小车的位置和姿态；
- `twist` 记录线速度和角速度。

运动过程中，`/odom` 的位置数据发生变化。转向过程中能够读到非零的 `angular.z`，停车后速度接近零。例如一次停止后的采样中：

```text
linear.x  ≈ 0.000042 m/s
angular.z ≈ 0.00000034 rad/s
```

![小车运动时的 odom 数据](images/20_odom_motion_sample.webp)

*图 19　小车运动过程中的位置、姿态和速度数据。*

![小车停止后的 odom 数据](images/21_odom_stop_sample.webp)

*图 20　小车停止后，`linear.x` 与 `angular.z` 均接近零。*

### 5.7 检查运动相关话题并录制 ROSbag

确认小车能够响应键盘指令后，我先重新加载 ROS Noetic 和 Catkin 工作空间环境，再检查本次仿真涉及的话题：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash

rostopic list | grep -E '^/(cmd_vel|odom|tf|tf_static|clock)$'
```

实际列出的主要话题为：

```text
/clock
/cmd_vel
/odom
/tf
/tf_static
```

这一步用于确认录制前控制指令、里程计、坐标变换和仿真时钟话题均已出现在 ROS Topic 列表中。

![ROS 运动相关话题检查](images/23_ros_topics_before_record.webp)

*图 24　录制前检查 `/clock`、`/cmd_vel`、`/odom`、`/tf` 和 `/tf_static`。*

随后创建专门保存录包的目录：

```bash
mkdir -p ~/catkin_ws/week3_rosbag
cd ~/catkin_ws/week3_rosbag
```

使用 `rosbag record` 录制小车运动过程：

```bash
rosbag record -O week3_car_run.bag \
  /clock \
  /cmd_vel \
  /odom \
  /tf \
  /tf_static
```

输入命令时，终端出现 `>` 续行提示。这是因为命令行末尾使用了反斜杠 `\`，Shell 正在等待下一行参数，并不是程序卡住。输入最后一个话题后，终端显示正在订阅各话题，并开始写入 `week3_car_run.bag`。录制过程中，我通过键盘让小车完成直行、转向和停止等动作，随后按 `Ctrl+C` 结束录制。

![ROSbag 开始录制](images/24_rosbag_record_start.webp)

*图 25　终端显示 rosbag 已订阅五个话题，并开始录制 `week3_car_run.bag`。*

### 5.8 使用 rosbag info 核对录制结果

录制结束后，在录包目录执行：

```bash
rosbag info week3_car_run.bag
```

实际检查结果如下：

| 检查项目 | 结果 |
| --- | ---: |
| 文件名 | `week3_car_run.bag` |
| 录制时长 | 97 秒 |
| 文件大小 | 10.6 MB |
| 消息总数 | 108,659 |
| `/clock` | 97,804 条 |
| `/cmd_vel` | 1,073 条 |
| `/odom` | 4,891 条 |
| `/tf` | 4,891 条 |

其中四个有数据的话题的消息数相加为 108,659，与 `rosbag info` 显示的消息总数一致。 本次提交包已将对应的原始二进制录包文件一并放入 `bags/week3_car_run.bag`，可在 ROS Noetic 环境中使用 `rosbag info bags/week3_car_run.bag` 检查，并通过 `rosbag play --clock bags/week3_car_run.bag` 回放。录制命令中也包含了 `/tf_static`，但最终 `rosbag info` 的话题统计没有列出该话题的消息项，因此报告只将实际显示出消息数量的话题作为录制结果进行统计，不把 `/tf_static` 写成已录得有效消息。

![ROSbag 信息检查](images/25_rosbag_info_summary.webp)

*图 26　使用 `rosbag info` 核对录包时长、文件大小、消息总数和各话题消息数量。*

### 5.9 关闭仿真后在 RViz 中回放

完成录制后，我先进行回放准备，将 ROS 时间切换为仿真时间：

```bash
source /opt/ros/noetic/setup.bash
rosparam set /use_sim_time true
rosparam get /use_sim_time
```

终端返回：

```text
true
```

![设置 use_sim_time](images/26_use_sim_time_true.webp)

*图 27　将 `/use_sim_time` 设置为 `true`，并通过 `rosparam get` 确认参数值。*

确认参数值后，我停止 Gazebo 仿真和键盘控制操作，并保留 ROS Master，随后启动 RViz：

```bash
source /opt/ros/noetic/setup.bash
source ~/catkin_ws/devel/setup.bash
rosrun rviz rviz
```

在 RViz 中进行以下设置：

1. 将 `Global Options → Fixed Frame` 设置为 `odom`。
2. 添加 `TF` 显示项，观察 `odom` 与 `base_link` 的坐标关系。
3. 添加 `Odometry` 显示项，将 Topic 设置为 `/odom`。
4. 调整 Odometry 的 `Keep` 参数，使 RViz 保留多帧历史位姿。

第一次检查时，RViz 的显示状态与 Fixed Frame 设置不匹配，画面中没有正常显示预期的里程计数据。重新检查后，将 Fixed Frame 调整为当前数据实际使用的 `odom`，并确认 Odometry 订阅 `/odom`。调整后，RViz 左侧 `Global Status` 和 `Odometry Status` 均显示 `OK`。

调试时，我还分别以 `odom` 和 `base_link` 为 Fixed Frame 观察坐标显示。以 `base_link` 为基准时，RViz 将车体作为当前观察参考；正式回放时则按任务要求切回 `odom`，以便观察车体相对里程计坐标系的历史运动。

![RViz 中以 odom 为参考的里程计显示](images/27_rviz_odometry_odom_keep100.webp)

*图 28　实时仿真阶段以 `odom` 为 Fixed Frame，添加 TF 与 Odometry 显示。*

![RViz 中以 base_link 为参考的显示](images/28_rviz_fixed_frame_base_link.webp)

*图 29　切换到 `base_link` 作为 Fixed Frame，检查车体参考系下的显示。*

最后使用带仿真时钟选项的命令回放录制文件：

```bash
cd ~/catkin_ws/week3_rosbag
rosbag play --clock week3_car_run.bag
```

回放终端出现 `[RUNNING] Bag Time` 和 `Duration` 信息，RViz 中的 TF 与 Odometry 显示随回放时间更新。由此可以在不重新运行 Gazebo 物理仿真的情况下，读取录制文件中的历史位姿数据。

![RViz 中的 ROSbag 回放](images/29_rviz_rosbag_playback_keep100.webp)

*图 30　使用 `rosbag play --clock` 回放录制数据，RViz 的 Fixed Frame 为 `odom`，Odometry 状态为 `OK`。*

在调整历史位姿显示时，我还尝试将 `Keep` 从较小值提高到 `5000`。数值提高后，RViz 保留了更多历史箭头，但不同时间点的箭头叠加较多，画面会变得拥挤。这个调整让我确认 `Keep` 控制的是历史位姿保留数量；最终以能够看出历史数据累积为准，没有继续追求画面上的细节美化。

![RViz 增加历史位姿保留数量](images/30_rviz_rosbag_playback_keep5000.webp)

*图 31　将 Odometry 的 `Keep` 调整为 `5000` 后，RViz 保留了更多历史位姿，箭头重叠也更加明显。*

### 5.10 录制话题与仿真时钟的作用

本次录制和回放涉及的主要话题作用如下：

| 话题 | 消息类型 | 保存的信息 |
| --- | --- | --- |
| `/cmd_vel` | `geometry_msgs/Twist` | 键盘控制发布的线速度和角速度指令 |
| `/odom` | `nav_msgs/Odometry` | 小车在 `odom` 参考系下的位置、姿态及速度信息 |
| `/tf` | `tf2_msgs/TFMessage` | 坐标系之间随时间变化的变换关系 |
| `/clock` | `rosgraph_msgs/Clock` | Gazebo 仿真运行时使用的模拟时间 |

录制时，Gazebo 发布 `/clock`。回放时，`rosbag play --clock` 从 bag 文件中重新发布仿真时钟；当 `/use_sim_time` 为 `true` 时，ROS 节点和 RViz 使用 `/clock` 作为 ROS 时间来源，而不是直接使用电脑的系统时间。这样，历史 `/odom` 与 `/tf` 数据就能按照录制时的时间戳在 RViz 中同步显示。

---

## 6. 遇到的问题与解决方法

本次实验记录了从初次运行失败到定位原因并恢复运行的过程。

### 6.1 ROS Master 未启动导致节点连接失败

在执行 `rosparam set /use_sim_time false`、`tf_echo` 或运行 TF 节点时，曾出现：

```text
Unable to communicate with master
Connection refused
```

原因是当时 ROS Master 未运行，相关节点无法向 Master 注册。

**解决方法：**

先在独立终端启动：

```bash
roscore
```

等待 `started core service [/rosout]` 出现后，再在其他终端分别加载 ROS 环境并运行 Turtlesim、TF 发布节点和查询命令。随后节点能够正常注册，`tf_echo` 可以读取变换数据。

### 6.2 ROS Service 调用参数格式问题

第一次使用 `rosservice call /add_two_ints` 时没有按服务定义提供请求参数，调用未能正常完成。

**解决方法：**

按照 YAML 请求格式明确提供 `a` 和 `b`：

```bash
rosservice call /add_two_ints "{a: 15, b: 25}"
```

之后成功返回：

```text
sum: 40
```

再使用 `100` 和 `200` 进行第二组测试，返回 `sum: 300`。

### 6.3 动态 TF 脚本需要加入 Catkin 安装列表

创建 `pose_to_tf.py` 后，需要让 Catkin 工作空间能够正确识别该 Python 节点。检查 `CMakeLists.txt` 时发现，原有 `catkin_install_python(PROGRAMS ...)` 列表没有包含新脚本。

**解决方法：**

将 `scripts/pose_to_tf.py` 加入 Python 节点安装列表，重新执行：

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

同时对 `pose_to_tf.py` 和 `static_sensor_tf.py` 执行 Python 语法检查，并设置可执行权限：

```bash
python3 -m py_compile \
  src/beginner_tutorials/scripts/pose_to_tf.py \
  src/beginner_tutorials/scripts/static_sensor_tf.py

chmod +x \
  src/beginner_tutorials/scripts/pose_to_tf.py \
  src/beginner_tutorials/scripts/static_sensor_tf.py
```

### 6.4 RViz 初始 Fixed Frame 不存在

首次打开 RViz 时，Global Options 中的 Fixed Frame 默认为 `map`，但当前 TF 树没有发布 `map` 坐标系，因此 RViz 显示 `Unknown frame map`。

**解决方法：**

将 Fixed Frame 改为当前 TF 树实际存在的 `odom`，再添加 TF 显示项。调整后 Global Status 中 Fixed Frame 显示 `OK`，能够显示车体与传感器坐标轴。

### 6.5 Gazebo 空世界文件复制失败

最初尝试从：

```text
/opt/ros/noetic/share/gazebo_ros/worlds/empty.world
```

复制空世界文件，终端提示：

```text
cp: cannot stat ... No such file or directory
```

原因是所使用的安装路径下不存在指定文件。

**解决方法：**

不再依赖该路径，直接创建 `worlds/week3.world`，使用 SDF 格式定义 `week3` 世界，并加入 `sun` 与 `ground_plane`。随后在 Launch 文件中通过 `world_name` 加载该世界。

### 6.6 Gazebo 首次启动时服务端异常退出

第一次启动自定义小车 Launch 时，Gazebo 服务端进程退出，日志中出现：

```text
Unable to start server
bind: Address already in use
```

日志提示 Gazebo 服务端监听端口已被占用，结合当时的进程检查，判断是此前 Gazebo 实例残留导致端口冲突。

**解决方法：**

先结束残留的 Gazebo 图形客户端和服务端：

```bash
pkill -TERM -x gzclient 2>/dev/null
pkill -TERM -x gzserver 2>/dev/null
pkill -TERM -x gazebo 2>/dev/null

sleep 3
```

随后检查进程，并使用：

```bash
rosnode cleanup
```

清理 Master 中无法连接的旧节点注册。重新加载 ROS 与 Catkin 环境，再次执行：

```bash
roslaunch beginner_tutorials spawn_week3_car.launch
```

第二次启动后，Gazebo 服务端和图形界面正常运行，小车模型成功生成。

![Gazebo 端口冲突日志](images/16_gazebo_port_conflict_log.webp)

*图 21　首次 Gazebo 启动时的服务端异常日志。*

![清理 Gazebo 残留进程](images/17_gazebo_process_cleanup.webp)

*图 22　结束旧 Gazebo 进程并检查残留进程。*

![重新启动 Gazebo 成功](images/18_gazebo_relaunch_success.webp)

*图 23　清理后重新启动，Gazebo 插件初始化并成功生成小车。*

### 6.7 四轮驱动插件的协方差参数警告

重新启动后，Gazebo 日志中出现：

```text
missing <covariance_x>, defaults to 0.000100
missing <covariance_y>, defaults to 0.000100
missing <covariance_yaw>, defaults to 0.010000
```

该信息属于插件参数警告，插件为缺少的协方差参数采用默认值。日志随后显示 `Starting GazeboRosSkidSteerDrive Plugin`，小车成功生成，键盘控制和 `/odom` 数据均能够运行。

因此，本次保留了该警告记录，并以插件成功启动及实际运动数据作为运行结果依据。

### 6.8 RViz 回放时没有显示预期的里程计数据

**故障现象：** 初次进入 RViz 后，TF 或 Odometry 显示没有按预期出现，Fixed Frame 与数据使用的参考系不一致时，RViz 无法正确转换显示数据。

**排查过程：** 我先检查左侧 `Global Options` 中的 Fixed Frame，再检查 Odometry 显示项的 Topic 是否指向 `/odom`。同时观察 `Global Status` 和 `Odometry Status`，避免只根据画面是否出现箭头判断数据是否正常。

**解决方法：** 将 Fixed Frame 改为当前里程计数据对应的 `odom`，确认 Odometry Topic 为 `/odom`，并重新播放 bag。调整后状态显示 `OK`，RViz 能够显示车体坐标关系和历史位姿。

### 6.9 Odometry 历史显示过少或画面过于拥挤

**故障现象：** `Keep` 数值较小时，RViz 中保留的历史位姿较少；将数值大幅提高后，多个历史箭头会集中叠加，影响观察。

**解决过程：** 我分别尝试了 `Keep = 100` 和 `Keep = 5000`。较小数值下显示相对简洁，但历史位姿较少；较大数值下能够保留更多历史数据，但箭头重叠明显。最终保留了能证明历史位姿持续累积的显示结果，并将这一现象记录在报告中。

---

## 7. 总结与心得

### 7.1 技术收获

1. **ROS Service：** 完成 `.srv` 接口定义、Python 服务端和客户端编写，理解请求由客户端发出、计算由服务端完成、结果再由服务端返回的过程。
2. **Catkin 构建：** 熟悉服务消息生成、功能包依赖配置以及 Python 节点安装规则。
3. **TF 坐标变换：** 理解动态 TF 与静态 TF 的区别，能够通过父子坐标系组织车体、雷达、IMU 和相机的空间关系。
4. **RViz：** 能够设置 Fixed Frame 并使用 TF 显示检查坐标系连接。
5. **URDF 与 Gazebo：** 完成四轮车模型结构定义、驱动插件配置和 Launch 启动。
6. **运动控制与里程计：** 使用键盘发布速度指令，并通过 `/cmd_vel` 和 `/odom` 观察控制输入与运动状态。
7. **ROSbag 录制与回放：** 录制 `/clock`、`/cmd_vel`、`/odom` 和 `/tf` 等话题，使用 `rosbag info` 核对数据，再通过 `rosbag play --clock` 在 RViz 中回放历史位姿。

### 7.2 调试过程中的收获

本周遇到的问题涉及 ROS Master、Catkin 构建、TF 参考系、Gazebo 文件路径、进程端口占用以及 RViz 回放显示。处理时逐步形成了先检查环境和节点状态，再核对 Topic、参数与日志的排查顺序。

例如，`Connection refused` 首先需要检查 ROS Master；RViz 的 `Unknown frame` 需要核对 Fixed Frame 是否存在于 TF 树；Gazebo 的 `Address already in use` 则需要检查是否存在残留服务进程；回放时画面不更新，还需要同时检查 `/use_sim_time`、`/clock`、Fixed Frame 和 Odometry Topic。通过这些排查过程，我逐渐理解了 ROS Master、仿真器、话题数据、时间戳和可视化工具之间的依赖关系。

### 7.3 与后续小车建图和定位的联系

本周建立的 `odom`、`base_link`、`laser`、`imu_link` 和相机坐标系，为后续接入真实传感器、检查传感器安装外参、理解机器人运动位姿以及开展定位与建图实验提供了基础。Gazebo 四轮车也将后续的速度控制、里程计和车体模型从单独的 ROS 节点练习推进到完整仿真场景。

---

## 8. 成果索引

| 实验内容 | 本周实际创建或生成的成果 |
| --- | --- |
| ROS Service | `srv/AddTwoInts.srv` |
| Service Python 节点 | `scripts/add_two_ints_server.py`、`scripts/add_two_ints_client.py` |
| Catkin 配置 | 修改后的 `package.xml`、`CMakeLists.txt` |
| 动态 TF | `scripts/pose_to_tf.py` |
| 静态 TF | `scripts/static_sensor_tf.py` |
| TF 树 | `frames.pdf` |
| Gazebo 世界 | `worlds/week3.world` |
| 四轮车模型 | `urdf/week3_car.urdf` |
| Gazebo 启动文件 | `launch/spawn_week3_car.launch` |
| ROSbag 录制文件 | `bags/week3_car_run.bag`（录制时保存在 `~/catkin_ws/week3_rosbag/`） |
| RViz 回放 | `rosbag play --clock`，Fixed Frame 为 `odom`，Odometry Topic 为 `/odom` |
| 实验截图 | `images/` |

---

## 9. 提交目录与文件组织

按照教师任务书，本周材料按以下结构整理：

```text
Week3/
├── team3_陈虹宇_week3_craft.md
├── frames.pdf
├── images/
├── srv/
│   └── AddTwoInts.srv
├── scripts/
│   ├── add_two_ints_server.py
│   ├── add_two_ints_client.py
│   ├── pose_to_tf.py
│   └── static_sensor_tf.py
├── urdf/
│   └── week3_car.urdf
├── worlds/
│   └── week3.world
├── launch/
│   └── spawn_week3_car.launch
└── bags/
    └── week3_car_run.bag
```

其中截图已放入 `images/` 并使用相对路径引用。服务定义、Python 脚本、TF 树 PDF、车模、世界文件、Launch 文件和 ROSbag 文件应一并放入相应目录，确保 GitHub 仓库中的 Week3 材料与本报告中的成果索引一致。

## 参考资料

1. 教师提供的《Week3任务要求》。
2. [ROS Noetic Documentation](https://wiki.ros.org/noetic)。
3. [ROS TF Documentation](https://wiki.ros.org/tf)。
4. [RViz Documentation](https://wiki.ros.org/rviz)。
5. [Gazebo Classic Documentation](https://classic.gazebosim.org/tutorials)。
6. [teleop_twist_keyboard](https://wiki.ros.org/teleop_twist_keyboard)。
