**GitHub 仓库地址：** [BIUH-Internship-Group3](https://github.com/hongyuchen039-oss/---3-2025020037)

# Week3 实验报告

| 基本信息 | 内容 |
| --- | --- |
| 姓名 | 陈虹宇 |
| 学号 | 2025020037 |
| 小组 | Team 3 |
| 实验日期 | 2026 年 12 月 13—14 日 |
| 实验环境 | Ubuntu 20.04.6 LTS / ROS 1 Noetic |
| 实验主题 | ROS Service、TF 坐标变换、RViz 可视化与 Gazebo 四轮小车仿真 |
| 报告版本 | craft（原始实验记录与录包复核修订） |

---

## 1. 实验任务与环境

### 1.1 实验目标

本周在 Week 2 已配置的 Ubuntu 20.04 与 ROS 1 Noetic 环境中继续开展 ROS 实训，主要围绕以下内容进行：

1. 在 `beginner_tutorials` 功能包中定义两整数求和服务，编写 Python 服务端和客户端，完成请求与响应。
2. 使用 Turtlesim 的位姿信息发布动态 TF，并为激光雷达、IMU 和相机建立静态 TF，生成 TF 树。
3. 在 RViz 中加载 TF 显示，以 `odom` 为 Fixed Frame 观察车体和传感器坐标系。
4. 使用 Gazebo Classic 创建四轮小车模型，接入键盘控制插件，观察 `/cmd_vel`、`/odom` 和 `/clock` 等话题，并完成 ROSbag 录制与 RViz 回放。

本周实验不是一次性完成的。实际操作中，我先后遇到过 ROS Master 未启动、Catkin 脚本安装配置遗漏、RViz Fixed Frame 不匹配、Gazebo 世界文件路径错误以及 Gazebo 进程端口冲突等问题。处理时没有直接重装环境，而是先检查终端输出、节点列表、话题列表和日志，再逐项调整配置并重新运行。报告保留这些实际排查过程，并区分已经观察到的结果、原始录包复核发现的问题和仍需重新验证的内容。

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

终端确认 ROS 发行版为 `noetic`，并能定位到 `beginner_tutorials` 功能包。以上是 12 月 13—14 日实际使用的工作空间。仓库中的 Week2 与 Week3 均包含名为 `beginner_tutorials` 的包，不能直接同时放入同一个 Catkin 工作空间。为避免同名包冲突，从 GitHub 重新构建时请按 [Week3 独立工作空间复现指南](README.md) 操作。

**材料来源：** 报告中的 31 张截图及 `bags/week3_car_run.bag` 为原实验记录和原始录包；仓库中的 Python 脚本、URDF、Launch 和 Catkin 配置为依据报告与截图整理重建的提交副本，静态语法及 XML 检查通过，但尚未在 Ubuntu/ROS Noetic/Gazebo 中重新运行验证。`frames.pdf` 是 TF 树截图导出的展示件，不是从虚拟机直接导出的原始 PDF。详见 [材料来源与录包校验说明](SUBMISSION_STATUS.md)。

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
3. 按 `x = msg.x - initial_pose[0]`、`y = msg.y - initial_pose[1]` 将后续位置转换为相对第一帧的平移量；Z 为 0。
4. 将偏航角 `theta` 转换为四元数。
5. 使用当前 ROS 时间戳发布 `odom → base_link`。

![动态 TF 程序](images/05_pose_to_tf_script.webp)

*图 6　实验阶段的 `pose_to_tf.py`。仓库整理版采用第一帧 X、Y 为平移原点，旧运行读数见 §3.3。*

### 3.2 发布传感器静态 TF

在 `scripts/static_sensor_tf.py` 中使用 `tf2_ros.StaticTransformBroadcaster` 发布传感器相对车体的安装变换。实际配置如下：

| 父坐标系 | 子坐标系 | 平移 X (m) | 平移 Y (m) | 平移 Z (m) | 旋转 RPY (rad) |
| --- | --- | ---: | ---: | ---: | --- |
| `base_link` | `laser` | 0.15 | 0.00 | 0.20 | `(0, 0, 0)` |
| `base_link` | `imu_link` | 0.00 | 0.00 | 0.10 | `(0, 0, 0)` |
| `base_link` | `camera_link` | 0.20 | 0.00 | 0.30 | `(0, 0, 0)` |
| `camera_link` | `camera_optical_frame` | 0.00 | 0.00 | 0.00 | `(-π/2, 0, -π/2)` |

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

在前期动态 TF 测试中，图 9 的初始平移读数约为 `[5.544, 5.544, 0.000]`。将小乌龟移动至 `(6.0, 6.0)`、偏航角设为 `0.5 rad` 后，图 10 记录的平移约为 `[6.000, 6.000, 0.000]`，偏航角约为 `28.648°`。这两张旧截图反映的是早期直接使用 Turtlesim 绝对 X、Y 的发布方式，不能作为仓库当前相对坐标脚本的运行证明。

按当前 [pose_to_tf.py](scripts/pose_to_tf.py) 的实现，若第一帧仍为 `(5.544, 5.544)`，计算结果应为：

| 位置 | Turtlesim X、Y | 早期截图的 TF 平移 | 当前脚本的预期 TF 平移 |
| --- | --- | --- | --- |
| 初始 | `(5.544, 5.544)` | `[5.544, 5.544, 0]` | `[0, 0, 0]` |
| 移动后 | `(6.000, 6.000)` | `[6.000, 6.000, 0]` | `[0.456, 0.456, 0]` |

当前脚本只减去初始平移，不减去初始偏航角；移动后的偏航角预期仍为 `0.5 rad`（约 `28.648°`）。右列是依据代码和旧截图坐标推算的预期值，并非重新运行后得到的实测读数。

![动态 TF 初始位姿读数](images/08_tf_echo_initial_pose.webp)

*图 9　早期绝对坐标版本的初始 `tf_echo` 读数（原始截图）。*

![小乌龟移动后的 TF 读数](images/09_tf_echo_after_turtle_move.webp)

*图 10　早期绝对坐标版本的小乌龟移动后读数（原始截图）。*

复现当前版本时，应先启动动态 TF 节点，等待第一帧位姿被记录，再调用：

```bash
rosservice call /turtle1/teleport_absolute "{x: 6.0, y: 6.0, theta: 0.5}"
```

在独立终端用以下命令逐项核对（每条命令持续输出，结束后再执行下一条）：

```bash
rosrun tf tf_echo odom base_link
rosrun tf tf_echo odom camera_optical_frame
rosrun tf tf_echo base_link camera_link
rosrun tf tf_echo base_link laser
rosrun tf tf_echo base_link imu_link
rosrun tf tf_echo camera_link camera_optical_frame
```

相机的变换路径为 `odom → base_link → camera_link → camera_optical_frame`。车体移动或转向时，`odom → base_link` 及 `odom → camera_optical_frame` 的位姿随之变化；相机和其他传感器相对其直接父坐标系的安装变换保持不变。按当前配置，上述移动后相机安装点相对 `odom` 的预期坐标约为 `[0.632, 0.552, 0.300]`（因为相机 0.20 m 的前向偏移也随车体偏航角旋转），光学坐标系与相机安装坐标系的原点重合但方向不同。该值同样为计算预期，尚需通过当前版本的 `tf_echo` 实测验证。

### 3.4 生成 TF 树

实验阶段使用 `view_frames.py` 检查坐标树连接关系，并保存 TF 树截图。树结构如下：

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

*图 11　实验阶段的 `view_frames.py` 结果，显示 odom、base_link 与传感器坐标系之间的连接关系。*

本次仓库中的 [frames.pdf](frames.pdf) 是将该截图导出的展示 PDF。完整复现后应运行 `rosrun tf2_tools view_frames.py`，核对每个子坐标系只有一个父坐标系，再以实际生成的 `frames.pdf` 替换展示件。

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

按任务书复现时，还应添加 `Axes` 显示项，将其 `Reference Frame` 设置为 `camera_link`，保持同一棵 Turtlesim TF 树，分别以 `odom` 和 `base_link` 为 Fixed Frame 截图。现有图 12 记录了任务 3 的 `odom` 显示；图 26 的 `base_link` 参考系截图属于 Gazebo 里程计阶段（见 §5.9），不能替代任务 3 同场景的两张对比图。任务 3 的 `Axes` 与 `base_link` 对比截图仍需补录验证。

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

键盘控制节点读取按键并发布 `geometry_msgs/Twist` 速度指令。通过键盘发布直行、转向和停车指令，并在 Gazebo 窗口中观察小车运动。初步实验确认了指令发布和模型运动，但仅凭画面及 `/cmd_vel` 不能确认运动方向符合指令；对原始录包的方向核对见 §5.6。

使用以下命令查看控制指令：

```bash
rostopic echo /cmd_vel
```

转向测试中，`linear.x` 为 `0.0`，`angular.z` 分别出现 `+1.0` 和 `-1.0`，对应两个相反方向的原地转向指令；这里的正负号描述输入，不代表车辆实际转向已正确。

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

运动过程中，`/odom` 的位置数据发生变化。转向过程中能够读到非零的 `angular.z`，停车后速度接近零。注意 `pose` 的参考系为 `odom`，`twist` 的参考系为 `child_frame_id`（此处为 `base_link`），因此需要把控制指令与车体坐标系中的里程计速度对齐后才能判断方向。例如一次停止后的采样中：

```text
linear.x  ≈ 0.000042 m/s
angular.z ≈ 0.00000034 rad/s
```

![小车运动时的 odom 数据](images/20_odom_motion_sample.webp)

*图 19　小车运动过程中的位置、姿态和速度数据。*

![小车停止后的 odom 数据](images/21_odom_stop_sample.webp)

*图 20　小车停止后，`linear.x` 与 `angular.z` 均接近零。*

**原始录包复核：运动方向存在不一致。** 对 [week3_car_run.bag](bags/week3_car_run.bag) 中的控制指令与里程计按仿真时间对齐，选取稳定直行片段（仿真时钟 909–911 秒；不是录制后的第 909–911 秒）：

| 话题与字段 | 样本数 | 实测值 |
| --- | ---: | --- |
| `/cmd_vel`：`linear.x` | 66 | `+0.50 m/s` |
| `/odom`：`twist.twist.linear.x` | 100 | 约 `−0.50 m/s` |

同期位姿变化也指向车体后方；稳定转向片段的里程计角速度符号同样与控制指令相反。因此，本次数据能够证明键盘控制、模型运动、里程计发布和停车链路已运行，但不能得出正向直行和转向方向正确的结论。具体原因尚未通过独立的仿真试验定位，可能涉及车轮关节轴向、车体前向约定、四轮驱动插件关节配置或里程计速度表达。应先分别测试纯正向直行、正角速度转向和负角速度转向，核对实际位姿与 `/odom` 符号，排除配置问题后重新录包。现有 bag 及截图保留原始数据，不修改为预期值。测试命令见 [复现指南](README.md)。

### 5.7 检查运动相关话题并录制 ROSbag

确认仿真中存在控制指令和里程计数据后，我先重新加载 ROS Noetic 和 Catkin 工作空间环境，再检查本次仿真涉及的话题：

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

*图 21　录制前检查 `/clock`、`/cmd_vel`、`/odom`、`/tf` 和 `/tf_static`。*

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

输入命令时，终端出现 `>` 续行提示。这是因为命令行末尾使用了反斜杠 `\`，Shell 正在等待下一行参数，并不是程序卡住。输入最后一个话题后，终端显示正在订阅各话题，并开始写入 `week3_car_run.bag`。录制过程中，我通过键盘发布直行、转向和停止等指令，随后按 `Ctrl+C` 结束录制。实际运动方向的偏差已在 §5.6 说明。

![ROSbag 开始录制](images/24_rosbag_record_start.webp)

*图 22　终端显示 rosbag 已订阅五个话题，并开始录制 `week3_car_run.bag`。*

### 5.8 使用 rosbag info 核对录制结果

录制结束后，在录包目录执行：

```bash
rosbag info week3_car_run.bag
```

实际检查结果如下：

| 检查项目 | 结果 |
| --- | ---: |
| 文件名 | `week3_car_run.bag` |
| 录制时长 | `rosbag info` 显示 97 秒；消息时间戳跨度约 97.8 秒 |
| 文件大小 | 11,101,267 bytes（约 10.6 MB） |
| 消息总数 | 108,659 |
| `/clock` | 97,804 条 |
| `/cmd_vel` | 1,073 条 |
| `/odom` | 4,891 条 |
| `/tf` | 4,891 条 |

四个话题的消息数相加为 108,659，与 `rosbag info` 显示的消息总数一致。本次提交了 [原始二进制录包](bags/week3_car_run.bag)，可在 ROS Noetic 环境的 `Week3/` 目录中执行 `rosbag info bags/week3_car_run.bag` 核对。原始录包中 `/tf` 发布的是 `odom → base_link`，没有录得 `/tf_static` 消息。任务书要求在车模发布静态 TF 时将其一并录入；当前录包仅能支持车体运动与轨迹回放，不包含完整传感器坐标树。若后续增加车模静态传感器 TF，应同时录制 `/tf_static` 并重新核验消息统计。

![ROSbag 信息检查](images/25_rosbag_info_summary.webp)

*图 23　使用 `rosbag info` 核对录包时长、文件大小、消息总数和各话题消息数量。*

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

*图 24　将 `/use_sim_time` 设置为 `true`，并通过 `rosparam get` 确认参数值。*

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

*图 25　实时仿真阶段以 `odom` 为 Fixed Frame，添加 TF 与 Odometry 显示。*

![RViz 中以 base_link 为参考的显示](images/28_rviz_fixed_frame_base_link.webp)

*图 26　切换到 `base_link` 作为 Fixed Frame，检查车体参考系下的显示。*

实验时使用了以下带仿真时钟选项的命令回放录制文件：

```bash
cd ~/catkin_ws/week3_rosbag
rosbag play --clock week3_car_run.bag
```

回放终端出现 `[RUNNING] Bag Time` 和 `Duration` 信息，RViz 中的 TF 与 Odometry 显示随回放时间更新。该截图保留的是当时的回放流程。由于原始 bag 本身已有 `/clock` 消息，完整回放又启用 `--clock` 时会同时重放记录的 `/clock` 与生成的回放时钟。

从仓库复现 **仅车体轨迹** 时，先停止 Gazebo、键盘控制和其他 TF 发布节点，保留 ROS Master；设 `/use_sim_time=true`，按上述设置启动 RViz，然后在 `Week3/` 下运行：

```bash
rosbag play --clock --pause bags/week3_car_run.bag --topics /odom /tf
```

按空格开始回放。这一命令仅播放 `/odom`、`/tf`，由 `--clock` 生成回放时钟，避免也重放原始 `/clock` 或向驱动节点发送旧控制指令；不需要重新运行 Gazebo 物理仿真。当前录包不包含完整传感器静态 TF，因此这里验证的是车体轨迹，不是整个传感器坐标树。

![RViz 中的 ROSbag 回放](images/29_rviz_rosbag_playback_keep100.webp)

*图 27　使用 `rosbag play --clock` 回放录制数据，RViz 的 Fixed Frame 为 `odom`，Odometry 状态为 `OK`。*

在调整历史位姿显示时，我还尝试将 `Keep` 从较小值提高到 `5000`。数值提高后，RViz 保留了更多历史箭头，但不同时间点的箭头叠加较多，画面会变得拥挤。这个调整让我确认 `Keep` 控制的是历史位姿保留数量；最终以能够看出历史数据累积为准，没有继续追求画面上的细节美化。

![RViz 增加历史位姿保留数量](images/30_rviz_rosbag_playback_keep5000.webp)

*图 28　将 Odometry 的 `Keep` 调整为 `5000` 后，RViz 保留了更多历史位姿，箭头重叠也更加明显。*

### 5.10 录制话题与仿真时钟的作用

本次录制和回放涉及的主要话题作用如下：

| 话题 | 消息类型 | 保存的信息 |
| --- | --- | --- |
| `/cmd_vel` | `geometry_msgs/Twist` | 键盘控制发布的线速度和角速度指令 |
| `/odom` | `nav_msgs/Odometry` | `odom` 参考系下的位姿；`base_link` 参考系下的速度 |
| `/tf` | `tf2_msgs/TFMessage` | 坐标系之间随时间变化的变换关系 |
| `/clock` | `rosgraph_msgs/Clock` | Gazebo 仿真运行时使用的模拟时间 |

录制时 Gazebo 发布 `/clock`，由 rosbag 保存原始仿真时钟消息。回放时，`rosbag play --clock` 根据 bag 的消息时间轴生成 `/clock`；若不限话题，录包中的原始 `/clock` 也会被重放。设置 `/use_sim_time=true` 后，ROS 节点与 RViz 使用 `/clock` 作为 ROS 时间来源。采用 §5.9 的限定话题命令，可在仅回放 `/odom` 和 `/tf` 时使用单一的回放时钟，使历史位姿按录制时间轴显示。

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

*图 29　首次 Gazebo 启动时的服务端异常日志。*

![清理 Gazebo 残留进程](images/17_gazebo_process_cleanup.webp)

*图 30　结束旧 Gazebo 进程并检查残留进程。*

![重新启动 Gazebo 成功](images/18_gazebo_relaunch_success.webp)

*图 31　清理后重新启动，Gazebo 插件初始化并成功生成小车。*

### 6.7 四轮驱动插件的协方差参数警告

重新启动后，Gazebo 日志中出现：

```text
missing <covariance_x>, defaults to 0.000100
missing <covariance_y>, defaults to 0.000100
missing <covariance_yaw>, defaults to 0.010000
```

该信息属于插件参数警告，插件为缺少的协方差参数采用默认值。日志随后显示 `Starting GazeboRosSkidSteerDrive Plugin`，小车成功生成，键盘控制和 `/odom` 数据均能够运行。

因此，本次保留了该警告记录，并以插件启动及实际运动数据作为链路运行的依据。协方差参数警告不等于已经定位了 §5.6 的运动方向偏差。

### 6.8 RViz 回放时没有显示预期的里程计数据

**故障现象：** 初次进入 RViz 后，TF 或 Odometry 显示没有按预期出现，Fixed Frame 与数据使用的参考系不一致时，RViz 无法正确转换显示数据。

**排查过程：** 我先检查左侧 `Global Options` 中的 Fixed Frame，再检查 Odometry 显示项的 Topic 是否指向 `/odom`。同时观察 `Global Status` 和 `Odometry Status`，避免只根据画面是否出现箭头判断数据是否正常。

**解决方法：** 将 Fixed Frame 改为当前里程计数据对应的 `odom`，确认 Odometry Topic 为 `/odom`，并重新播放 bag。调整后状态显示 `OK`，RViz 能够显示车体坐标关系和历史位姿。

### 6.9 Odometry 历史显示过少或画面过于拥挤

**故障现象：** `Keep` 数值较小时，RViz 中保留的历史位姿较少；将数值大幅提高后，多个历史箭头会集中叠加，影响观察。

**解决过程：** 我分别尝试了 `Keep = 100` 和 `Keep = 5000`。较小数值下显示相对简洁，但历史位姿较少；较大数值下能够保留更多历史数据，但箭头重叠明显。最终保留了能证明历史位姿持续累积的显示结果，并将这一现象记录在报告中。

### 6.10 小车指令与里程计速度符号不一致（录包复核发现）

**现象：** 原始数据在稳定直行和转向片段中出现控制输入与实际里程计速度符号相反的情况，见 §5.6。

**下一步排查：** 在独立仿真中分别测试三种单一速度指令，检查 URDF 中四个关节的 `axis`、车体坐标轴及插件的左右轮关节映射，同时对照 Gazebo 位姿、`/odom` 速度和 TF。现阶段尚未确认具体原因，也没有重录修正后的 bag；不能将此问题写成已经解决。

---

## 7. 总结与心得

### 7.1 技术收获

1. **ROS Service：** 完成 `.srv` 接口定义、Python 服务端和客户端编写，理解请求由客户端发出、计算由服务端完成、结果再由服务端返回的过程。
2. **Catkin 构建：** 熟悉服务消息生成、功能包依赖配置以及 Python 节点安装规则。
3. **TF 坐标变换：** 理解动态 TF 与静态 TF 的区别，能够通过父子坐标系组织车体、雷达、IMU 和相机的空间关系。
4. **RViz：** 能够设置 Fixed Frame 并使用 TF 显示检查坐标系连接。
5. **URDF 与 Gazebo：** 完成四轮车模型结构定义、驱动插件配置和 Launch 启动。
6. **运动控制与里程计：** 使用键盘发布速度指令，通过 `/cmd_vel` 与 `/odom` 对照控制输入与运动状态；原始录包复核发现方向符号不一致，说明仅看到小车运动不足以验证控制方向。
7. **ROSbag 录制与回放：** 录制 `/clock`、`/cmd_vel`、`/odom` 和 `/tf` 四个有效话题，使用 `rosbag info` 核对统计，再通过 `rosbag play --clock` 在 RViz 中回放车体历史位姿。

### 7.2 调试过程中的收获

本周遇到的问题涉及 ROS Master、Catkin 构建、TF 参考系、Gazebo 文件路径、进程端口占用以及 RViz 回放显示。处理时逐步形成了先检查环境和节点状态，再核对 Topic、参数与日志的排查顺序。

例如，`Connection refused` 首先需要检查 ROS Master；RViz 的 `Unknown frame` 需要核对 Fixed Frame 是否存在于 TF 树；Gazebo 的 `Address already in use` 则需要检查是否存在残留服务进程；回放时画面不更新，还需要同时检查 `/use_sim_time`、`/clock`、Fixed Frame 和 Odometry Topic。通过这些排查过程，我逐渐理解了 ROS Master、仿真器、话题数据、时间戳和可视化工具之间的依赖关系。

### 7.3 与后续小车建图和定位的联系

本周建立的 `odom`、`base_link`、`laser`、`imu_link` 和相机坐标系，为后续接入真实传感器、检查传感器安装外参、理解机器人运动位姿以及开展定位与建图实验提供了基础。Gazebo 四轮车也将后续的速度控制、里程计和车体模型从单独的 ROS 节点练习推进到完整仿真场景。后续应优先确认动态 TF 的相对原点和小车实际运动方向，补齐任务 3 同场景参考系对比及原始 TF 树 PDF，并按独立工作空间流程复现，避免将尚未通过验证的结果作为已完成验收的成果。

---

## 8. 成果索引

| 实验内容 | 仓库文件与说明 |
| --- | --- |
| ROS Service | [AddTwoInts.srv](srv/AddTwoInts.srv) |
| Service Python 节点 | [服务端](scripts/add_two_ints_server.py)、[客户端](scripts/add_two_ints_client.py) |
| Catkin 配置 | [package.xml](package.xml)、[CMakeLists.txt](CMakeLists.txt) |
| 动态 TF | [pose_to_tf.py](scripts/pose_to_tf.py) |
| 静态 TF | [static_sensor_tf.py](scripts/static_sensor_tf.py) |
| TF 树 | [frames.pdf](frames.pdf)（截图导出的展示件） |
| Gazebo 世界 | [week3.world](worlds/week3.world) |
| 四轮车模型 | [week3_car.urdf](urdf/week3_car.urdf) |
| Gazebo 启动文件 | [spawn_week3_car.launch](launch/spawn_week3_car.launch) |
| ROSbag 录制文件 | [week3_car_run.bag](bags/week3_car_run.bag)（原始录包） |
| RViz 回放 | §5.9–5.10；Fixed Frame 为 `odom`，Odometry Topic 为 `/odom` |
| 实验截图 | [images/](images/)（31 张原始截图） |
| 复现流程与材料来源 | [README.md](README.md)、[SUBMISSION_STATUS.md](SUBMISSION_STATUS.md) |

---

## 9. 提交目录与文件组织

```text
Week3/
├── team3_陈虹宇_week3_craft.md
├── README.md
├── SUBMISSION_STATUS.md
├── README_提交说明.txt
├── package.xml
├── CMakeLists.txt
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
    ├── week3_car_run.bag
    └── README_录包数据说明.txt
```

截图使用相对路径引用，原始录包和截图保持不变。本次 craft 修订完善了报告中的实测结论与复现说明，未声称已重新完成 ROS/Gazebo 实机验证。

## 参考资料

1. 教师提供的《Week3任务要求》。
2. [ROS Noetic Documentation](https://wiki.ros.org/noetic)。
3. [ROS TF Documentation](https://wiki.ros.org/tf)。
4. [RViz Documentation](https://wiki.ros.org/rviz)。
5. [Gazebo Classic Documentation](https://classic.gazebosim.org/tutorials)。
6. [teleop_twist_keyboard](https://wiki.ros.org/teleop_twist_keyboard)。
