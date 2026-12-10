**GitHub 仓库地址：** [https://github.com/hongyuchen039-oss/BIUH-Internship-Group3](https://github.com/hongyuchen039-oss/BIUH-Internship-Group3)

# Week2 实验报告（Final）

**姓名：** 陈虹宇  
**学号：** 2025020037  
**提交版本：** Final（周五）  
**实验日期：** 2026 年 12 月 7 日  
**实验主题：** Linux 基础、Python 编程、ROS1 Noetic、Catkin 工作空间、Turtlesim 与 Launch 入门

---

## 1. 实验任务与环境

本周在 Windows 宿主机的 **VMware Workstation** 中安装并配置 **Ubuntu 20.04.6 LTS**，随后完成 Linux 基础命令、Python 基础编程、ROS Noetic 安装验证、Catkin 工作空间与发布订阅实验、Turtlesim 运动控制，以及多乌龟 launch、rqt_graph、rqt_plot 等附加实验。

本次实验并不是一次性顺利完成，而是经历了：

- Ubuntu 初装后的软件更新提示；
- APT 软件源不完整；
- 命令输入错误（如 `Ssudo`）；
- IPv6 下载失败；
- ROS 软件源添加后忘记刷新索引；
- 多个 listener 节点重名导致图中出现多个订阅者；
- rqt_plot 历史曲线残留导致图像读数容易误判。

因此，本报告不仅记录**最终成功结果**，也同步保留**试错过程与解决方案**，更符合真实实验过程。

### 1.1 实验环境

| 项目 | 实际环境 |
|---|---|
| 宿主机 | Windows |
| 虚拟化软件 | VMware Workstation |
| Linux 系统 | Ubuntu 20.04.6 LTS (focal) |
| Python | 3.8.10 |
| 内存 / Swap | 3.8 GiB / 2 GiB |
| 根分区 | 49 GiB，总可用约 35 GiB |
| VMware Tools | `open-vm-tools` + `open-vm-tools-desktop` |
| ROS | ROS1 Noetic |
| `ros_comm` 版本 | 1.17.4 |
| Catkin | 0.8.12 |

环境检查命令：

```bash
lsb_release -a
python3 --version
free -h
df -h /
```

![图1 Ubuntu 与 Python 环境检查](environment/screenshots/00_environment.webp)

*图1：系统版本、Python 版本、内存与磁盘空间检查。*

### 1.2 Ubuntu 初始化与更新提示

Ubuntu 第一次进入图形界面后，系统弹出更新提示，说明自 20.04 发布以来已有更新可安装；同时在 “Software & Updates” 中可看到软件缓存刷新过程。这一步说明系统已经具备通过软件源进行更新与安装的基本能力。

![图2 初次进入系统后的更新提示](troubleshooting/screenshots/00_update_prompt.webp)

![图3 Software & Updates 刷新软件缓存](troubleshooting/screenshots/00_cache_refresh.webp)

### 1.3 创建 Week2 实验目录

```bash
mkdir -p ~/Week2/{task1,task2,task3,task4,task5,screenshots}
```

---

## 2. 任务1：Linux 基础命令练习

### 2.1 文件创建、移动与删除

```bash
cd ~/Week2/task1
mkdir demo
touch hello.txt
ls -l
mv hello.txt demo/
ls -l demo/
rm demo/hello.txt
ls -l demo/
```

先创建 `demo` 目录和空文件 `hello.txt`，再将其移动到子目录并删除。最终 `ls -l demo/` 仅显示 `total 0`，说明删除成功。

![图4 文件操作](task1/screenshots/01_file_operations.webp)

### 2.2 grep 递归检索

```bash
echo "Hello ROS" > test.txt
echo "Learning Linux" >> test.txt
echo "ROS Noetic" >> test.txt
echo "ROS Tutorial" > demo/example.txt
cat test.txt
grep -rn "ROS" .
```

其中：

- `>` 表示覆盖写入；
- `>>` 表示追加写入；
- `grep -r` 表示递归查找；
- `-n` 表示输出匹配的行号；
- `.` 表示当前目录。

实际匹配结果共三处：

- `demo/example.txt` 第 1 行；
- `test.txt` 第 1 行；
- `test.txt` 第 3 行。

![图5 grep 检索结果](task1/screenshots/02_grep.webp)

### 2.3 apt 安装软件包与 dpkg 验证

本实验将 VMware 客户机增强工具作为软件安装示例对象。由于最开始软件源并不完整，所以我先修复 APT 软件源，之后再执行安装命令：

```bash
sudo apt update
sudo apt install open-vm-tools open-vm-tools-desktop -y
dpkg -l | grep open-vm-tools
```

安装过程显示额外拉取了依赖包，最终成功安装：

- `open-vm-tools`
- `open-vm-tools-desktop`

`dpkg -l` 输出中两项前缀均为 `ii`，说明软件包已经成功安装到系统中。

![图6 open-vm-tools 安装过程（截图1）](task1/screenshots/03_apt_install.webp)

![图7 open-vm-tools 安装过程（截图2）](task1/screenshots/03b_open_vm_tools_install.webp)

![图8 dpkg 验证已安装（截图1）](task1/screenshots/04_dpkg_verify.webp)

![图9 dpkg 验证已安装（截图2）](task1/screenshots/04b_open_vm_tools_verify.webp)

### 2.4 ps 与 kill 进程管理

```bash
sleep 300 &
PID=$!
ps -p $PID
kill $PID
wait $PID
ps -p $PID
```

说明：

- `&`：后台运行；
- `$!`：获取最近后台进程 PID；
- `ps -p`：查看指定 PID 的进程；
- `kill`：结束进程；
- `wait`：等待后台进程退出。

实验中启动 `sleep 300` 后获取到对应 PID，执行 `kill` 后终端显示 `Terminated`，再次执行 `ps -p $PID` 只剩表头，说明进程已被成功终止。

![图10 进程查询与终止](task1/screenshots/05_ps_kill.webp)

---

## 3. 任务2：Python 基础编程练习

两个脚本均位于 `~/Week2/task2` 中，使用系统自带 Python 3 运行。

### 3.1 hello.py：输出问候语

[hello.py 源码](task2/hello.py)

```python
print("Hello, Python!")
```

运行命令：

```bash
cd ~/Week2/task2
python3 hello.py
```

终端输出 `Hello, Python!`，与题目要求一致。

![图11 hello.py 运行结果](task2/screenshots/06_hello_python.webp)

### 3.2 sum.py：输入两个整数并求和

[sum.py 源码](task2/sum.py)

```python
a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))

print("Sum:", a + b)
```

运行方式：

```bash
python3 sum.py
```

程序通过 `input()` 获取输入，用 `int()` 完成字符串到整数的转换，然后输出求和结果。

题目要求中的两组测试如下：

| 测试 | 输入1 | 输入2 | 预期结果 | 实际结果 |
|---|---:|---:|---:|---|
| 1 | 2 | 3 | 5 | `Sum: 5` |
| 2 | -2 | 5 | 3 | `Sum: 3` |

此外我还额外测试了 `6 + 7 = 13` 与 `-6 + (-9) = -15`，均输出正确，说明程序逻辑正常。

![图12 sum.py 多组测试结果](task2/screenshots/07_sum_python.webp)

---

## 4. 任务3：ROS1 Noetic 安装验证

### 4.1 添加 ROS 软件源并安装 Noetic

由于实验室环境使用 **Ubuntu 20.04**，因此选择与其匹配的 **ROS Noetic**。安装时使用了 `ros-apt-source` 官方配置包，并在网络不稳定时强制使用 IPv4。

```bash
sudo apt -o Acquire::ForceIPv4=true update
sudo apt install curl ca-certificates software-properties-common -y
curl -4 -fL https://github.com/ros-infrastructure/ros-apt-source/releases/download/1.1.0/ros-apt-source_1.1.0.focal_all.deb -o /tmp/ros-apt-source.deb
sudo apt install /tmp/ros-apt-source.deb
sudo apt -o Acquire::ForceIPv4=true update
apt-cache policy ros-noetic-desktop-full
sudo apt -o Acquire::ForceIPv4=true install ros-noetic-desktop-full -y
```

在第一次尝试时，我曾遇到“找不到 `ros-noetic-desktop-full`”的问题，原因不是 ROS 不支持，而是**新增软件源之后还没有再次执行 `apt update`**。重新刷新索引后，`apt-cache policy ros-noetic-desktop-full` 成功显示候选版本，之后顺利完成 Noetic 安装。

![图13 ROS 仓库与候选版本检查](task3/screenshots/extra_ros_source.webp)

![图14 ROS Noetic 安装完成](task3/screenshots/extra_ros_install.webp)

### 4.2 配置 ROS 环境变量

```bash
echo "source /opt/ros/noetic/setup.bash" >> ~/.bashrc
source ~/.bashrc
rosversion -d
echo $ROS_DISTRO
echo $ROS_VERSION
printenv | grep ROS
```

实际输出包含：

- `ROS_DISTRO=noetic`
- `ROS_VERSION=1`
- `ROS_PYTHON_VERSION=3`
- `ROS_PACKAGE_PATH=/opt/ros/noetic/share`
- `ROS_MASTER_URI=http://localhost:11311`

说明 ROS 环境已正确加载。

![图15 ROS 环境变量](task3/screenshots/10_ros_env.webp)

### 4.3 rosdep 初始化

```bash
sudo apt -o Acquire::ForceIPv4=true install python3-rosdep build-essential -y
sudo rosdep init
rosdep update --include-eol-distros
```

`rosdep init` 会在 `/etc/ros/rosdep/sources.list.d/` 下生成默认规则文件，`rosdep update` 负责从网络拉取依赖规则。由于 Noetic 已进入 EOL 状态，因此更新时使用了 `--include-eol-distros`。

![图16 rosdep 初始化与更新](task3/screenshots/extra_rosdep_init.webp)

### 4.4 roscore 与 rosnode 验证

终端 A：

```bash
roscore
```

终端 B：

```bash
rosnode list
```

实际看到 `started core service [/rosout]`，随后 `rosnode list` 输出 `/rosout`，说明 ROS Master 与基础通信环境均正常工作。

![图17 roscore 启动](task3/screenshots/08_roscore.webp)

![图18 rosnode list 输出](task3/screenshots/09_rosnode_list.webp)

---

## 5. 任务4：Catkin 工作空间与功能包

### 5.1 创建工作空间

```bash
mkdir -p ~/catkin_ws/src
cd ~/catkin_ws
catkin_make
ls
source ~/catkin_ws/devel/setup.bash
echo "source ~/catkin_ws/devel/setup.bash" >> ~/.bashrc
source ~/.bashrc
echo $ROS_PACKAGE_PATH
```

编译后出现：

- `build/`
- `devel/`
- `src/`

其中：

- `src`：源代码目录；
- `build`：构建中间文件；
- `devel`：开发环境与运行入口。

实际 `ROS_PACKAGE_PATH` 为：

```text
/home/hongyuchen/catkin_ws/src:/opt/ros/noetic/share
```

说明当前工作空间已成功叠加到系统 ROS 环境之上。

![图19 Catkin 工作空间初始化](task4/screenshots/11_catkin_make.webp)

### 5.2 创建 beginner_tutorials 功能包

```bash
cd ~/catkin_ws/src
catkin_create_pkg beginner_tutorials rospy std_msgs geometry_msgs
cd beginner_tutorials
mkdir -p scripts launch
ls -l
```

依赖说明：

- `rospy`：Python 版 ROS API；
- `std_msgs`：标准消息类型；
- `geometry_msgs`：速度、位姿等几何消息类型。

创建成功后，功能包目录中包含：

- `package.xml`
- `CMakeLists.txt`
- `scripts/`
- `launch/`

![图20 功能包创建与目录结构](task4/screenshots/12_package.webp)

### 5.3 hello_ros.py：最小 ROS 节点

[hello_ros.py 源码](task4/beginner_tutorials/scripts/hello_ros.py)

```python
#!/usr/bin/env python3
import rospy

rospy.init_node("hello_ros")
rospy.loginfo("Hello, ROS!")
```

运行步骤：

```bash
cd ~/catkin_ws/src/beginner_tutorials/scripts
chmod +x hello_ros.py
cd ~/catkin_ws
catkin_make
source devel/setup.bash
rospack find beginner_tutorials
rosrun beginner_tutorials hello_ros.py
```

程序成功输出 `Hello, ROS!`，说明自定义 Python ROS 节点已经可以被 Catkin 和 `rosrun` 正常识别。

![图21 hello_ros 节点编译与运行](task4/screenshots/13_hello_ros.webp)

### 5.4 Publisher / Subscriber 通信实验

在 `scripts/` 中编写：

- [talker.py](task4/beginner_tutorials/scripts/talker.py)
- [listener.py](task4/beginner_tutorials/scripts/listener.py)

为使 Python 脚本能够通过 Catkin 正常安装与运行，需要在 `CMakeLists.txt` 末尾加入：

```cmake
catkin_install_python(PROGRAMS
  scripts/hello_ros.py
  scripts/talker.py
  scripts/listener.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```

![图22 CMakeLists.txt 中新增 Python 节点安装规则](task4/screenshots/14_cmake.webp)

重新编译：

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

![图23 重新编译后生成节点入口](task4/screenshots/extra_build.webp)

运行方式：

```bash
# 终端A
roscore

# 终端B
rosrun beginner_tutorials talker.py

# 终端C
rosrun beginner_tutorials listener.py
```

实验现象：

- talker 周期性发布 `hello world + 时间戳`；
- listener 连续输出 `I heard: [...]`；
- 两者通信成功，频率约为 10 Hz。

![图24 Talker 与 Listener 终端通信结果](task4/screenshots/15_talker_listener.webp)

随后运行：

```bash
rostopic info /chatter
rosrun rqt_graph rqt_graph
```

最终图中形成标准通信链：

`talker → /chatter → listener`

![图25 rqt_graph 显示通信关系](task4/screenshots/16_rqt_graph.webp)

### 5.5 anonymous 对照实验

我将 `listener.py` 中的：

```python
rospy.init_node("listener", anonymous=True)
```

临时改为：

```python
rospy.init_node("listener")
```

然后在两个终端中先后运行 listener。结果是：

- 后启动节点成功注册；
- 先启动节点收到 `new node registered with same name`；
- 原节点被系统关闭。

这说明：**如果节点同名且不启用 `anonymous=True`，后注册的节点会顶掉前一个同名节点。**

![图26 anonymous 对照实验：同名节点冲突](task4/screenshots/extra_anonymous.webp)

### 5.6 通信机制理解

| 接口 | 作用 |
|---|---|
| `rospy.Publisher` | 创建发布者 |
| `publish()` | 发布消息 |
| `rospy.Subscriber` | 订阅消息 |
| `callback()` | 处理收到的消息 |
| `queue_size=10` | 控制发布队列大小 |
| `rospy.Rate(10)` | 控制循环频率约 10Hz |
| `rospy.spin()` | 持续保持订阅节点运行 |
| `rospy.is_shutdown()` | 检查是否退出 |
| `rospy.loginfo()` | 输出 ROS 日志 |

---

## 6. 任务5：Turtlesim 小乌龟基础

### 6.1 键盘控制

运行：

```bash
# 终端B
rosrun turtlesim turtlesim_node

# 终端C
rosrun turtlesim turtle_teleop_key
```

控制终端保持焦点后，使用方向键控制小乌龟运动。实验中小乌龟在画布上留下不规则轨迹，说明键盘控制成功。

![图27 键盘控制终端与话题查询](task5/screenshots/17_keyboard_terminal.webp)

![图28 键盘控制形成的轨迹](task5/screenshots/17_keyboard_trajectory.webp)

### 6.2 话题查询与直线运动控制

```bash
rostopic list
rostopic info /turtle1/cmd_vel
rosservice call /reset
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

结果如下：

| 项目 | 结果 |
|---|---|
| 速度控制话题 | `/turtle1/cmd_vel` |
| 消息类型 | `geometry_msgs/Twist` |
| 订阅者 | `/turtlesim` |
| 位姿话题 | `/turtle1/pose` |
| 控制效果 | 小乌龟沿直线前进 |

当小乌龟移动到边界时，终端出现 `Oh no! I hit the wall!` 警告，这说明话题控制成功，但仿真窗口存在边界约束。

![图29 rostopic 控制直线运动](task5/screenshots/18_topic_control.webp)

### 6.3 Python 节点画圆

[draw_circle.py 源码](task5/draw_circle.py)

核心思路：持续向 `/turtle1/cmd_vel` 发送：

- `linear.x = 1.0`
- `angular.z = 1.0`

运行：

```bash
chmod +x draw_circle.py
rosservice call /reset
rosrun beginner_tutorials draw_circle.py
```

结果是小乌龟在窗口中画出圆形轨迹。理论上当线速度与角速度均为 1 时，圆的理论半径为：

\[
R = \frac{v}{|\omega|} = 1
\]

对应周期约为：

\[
T = \frac{2\pi}{|\omega|} \approx 6.28s
\]

![图30 Python 控制小乌龟画圆](task5/screenshots/19_draw_circle.webp)

---

## 7. 附加题：多乌龟 Launch、rqt_graph 与 rqt_plot

### 7.1 Launch 文件与命名空间

在 `beginner_tutorials/launch/` 中创建 [multi_turtle.launch](bonus/multi_turtle.launch)：

```xml
<launch>
  <group ns="sim1">
    <node pkg="turtlesim" type="turtlesim_node" name="turtlesim" />
  </group>
  <group ns="sim2">
    <node pkg="turtlesim" type="turtlesim_node" name="turtlesim" />
  </group>
</launch>
```

启动：

```bash
roslaunch beginner_tutorials multi_turtle.launch
```

再检查：

```bash
rosnode list
rostopic list
```

成功启动两个独立仿真实例：

- `/sim1/turtlesim`
- `/sim2/turtlesim`

对应话题分别带有自己的命名空间前缀，因此互不干扰。

![图31 多乌龟 launch 启动结果](bonus/screenshots/20_multi_turtle.webp)

### 7.2 两只乌龟独立控制

分别发布：

```bash
# sim1：直线
rostopic pub -r 2 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 0.5}, angular: {z: 0.0}}'

# sim2：画圆
rostopic pub -r 10 /sim2/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0}, angular: {z: 1.0}}'
```

实验现象：

- `sim1` 中的小乌龟留下直线轨迹；
- `sim2` 中的小乌龟留下圆形轨迹。

说明两个命名空间下的控制链完全独立。

![图32 两个仿真窗口中的不同轨迹](bonus/screenshots/21_multi_control.webp)

### 7.3 rqt_graph 可视化

在两个速度发布程序运行时执行：

```bash
rosrun rqt_graph rqt_graph
```

图中清楚显示两条独立链路：

- `rostopic → /sim1/turtle1/cmd_vel → /sim1/turtlesim`
- `rostopic → /sim2/turtle1/cmd_vel → /sim2/turtlesim`

![图33 多实例通信拓扑（rqt_graph）](bonus/screenshots/22_multi_rqt_graph.webp)

### 7.4 rqt_plot 速度曲线

为得到更连续、可分析的速度曲线，我编写了 [velocity_test.py](bonus/velocity_test.py)，程序会按阶段发布不同线速度，并在最后发送 0 速度停止。运行方式如下：

```bash
# 终端A
roslaunch beginner_tutorials multi_turtle.launch

# 终端B
rosservice call /sim1/reset
rosrun beginner_tutorials velocity_test.py

# 终端C
rosrun rqt_plot rqt_plot /sim1/turtle1/cmd_vel/linear/x
```

程序设计的速度序列为：

| 阶段 | `linear.x` | `angular.z` | 预期时长 |
|---|---:|---:|---:|
| 1 | 0.5 | 0.0 | 3s |
| 2 | 1.0 | 0.0 | 3s |
| 3 | 2.0 | 0.0 | 3s |
| 4 | 1.0 | 0.0 | 3s |
| 5 | 0.5 | 0.0 | 3s |
| 6 | 0.0 | 0.0 | 3s |

最终日志中依次出现：

- `Velocity test started.`
- `Linear velocity: 0.5`
- `Linear velocity: 1.0`
- `Linear velocity: 2.0`
- `Linear velocity: 1.0`
- `Linear velocity: 0.5`
- `Linear velocity: 0.0`
- `Velocity test completed.`

rqt_plot 图中右侧完整部分对应的是第二次完整实验；左侧长斜线来自第一次被中断的实验残留数据。也就是说，**那条长斜线并不代表真实的连续减速，而只是 rqt_plot 连接两段不连续采样点造成的显示效果。**

![图34 rqt_plot 最终速度曲线与终端日志](bonus/screenshots/23_rqt_plot.webp)

---

## 8. 试错过程与解决方案

这一部分专门记录本次实验中的真实问题与处理过程。

### 8.1 命令输入错误：`Ssudo`

在第一次更新软件源时，我把 `sudo` 误写成了 `Ssudo`，系统提示 `Command 'Ssudo' not found`。这个错误虽然简单，但说明 Linux 命令区分大小写，命令拼写必须严格准确。

随后改正为 `sudo apt update`，系统正常执行并显示可升级软件包数量。

![图35 命令拼写错误与修正后的 update](troubleshooting/screenshots/00_ssudo_and_update.webp)

**解决方法：** 仔细检查命令大小写与拼写，尤其是 `sudo`、`python3`、`rosrun` 这类高频命令。

### 8.2 软件源不完整导致依赖问题

在最开始安装 `open-vm-tools-desktop` 时，系统报出 `Unmet dependencies`。进一步查看 `/etc/apt/sources.list` 后发现，当时系统几乎只有 `focal-security` 相关条目，而缺少常规仓库与更新仓库，因此依赖无法完整解析。

![图36 软件源恢复前](troubleshooting/screenshots/01_sources_before.webp)

之后通过图形界面的 **Software & Updates** 恢复完整仓库，再执行软件缓存刷新，系统即可正常安装相关软件。

![图37 软件源恢复后](troubleshooting/screenshots/02_sources_after.webp)

**解决方法：** 补全基础仓库、更新仓库与安全仓库，再重新 `apt update`。

### 8.3 IPv6 网络不可达

APT 访问软件源时曾出现：

- `Network is unreachable`
- 连接目标为 IPv6 地址

这说明当前虚拟机网络环境对 IPv6 支持不稳定。

![图38 IPv6 下载失败](troubleshooting/screenshots/03_ipv6_error.webp)

于是我改用：

```bash
sudo apt -o Acquire::ForceIPv4=true update
```

之后更新成功，软件包索引恢复正常。

![图39 强制 IPv4 后更新成功（原截图）](troubleshooting/screenshots/04_ipv4_success.webp)

![图40 强制 IPv4 后再次验证成功](troubleshooting/screenshots/04b_ipv4_update_retry.webp)

**解决方法：** 对 APT 命令增加 `-o Acquire::ForceIPv4=true`，避免 IPv6 导致的软件源访问失败。

### 8.4 `apt upgrade` 中出现 Ubuntu Pro / ESM 提示

执行：

```bash
sudo apt upgrade
```

时，系统提示部分安全更新需要 **Ubuntu Pro with esm-infra**。这并不表示系统损坏，而是说明 Ubuntu 20.04 的部分扩展安全维护进入了 Ubuntu Pro 范围。

![图41 apt upgrade 与 Ubuntu Pro 提示](troubleshooting/screenshots/04c_upgrade_and_ubuntu_pro_notice.webp)

**我的处理方式：**

- 不把这个提示误判为“安装失败”；
- 本周课程实验只需保证 ROS、Python、Catkin、Turtlesim 能正常使用；
- 因此继续完成实验，不强制注册 Ubuntu Pro。

### 8.5 ROS 软件包找不到

安装 `ros-apt-source` 后，如果直接执行：

```bash
apt-cache policy ros-noetic-desktop-full
```

有可能看到“找不到软件包”的现象。我的第一次尝试就遇到了这个问题。原因是：**新仓库已经加入系统，但索引还没有刷新。**

**解决方法：** 再执行一次：

```bash
sudo apt -o Acquire::ForceIPv4=true update
```

刷新之后，`ros-noetic-desktop-full` 就能被成功识别。

### 8.6 Catkin 目录创建错误

第一次创建工作空间时，我在还没有进入 `beginner_tutorials` 目录前就执行了：

```bash
mkdir -p scripts launch
```

导致 `scripts` 和 `launch` 被误建在 `~/catkin_ws` 根目录下。后来发现 `cd beginner_tutorials` 失败后，使用：

```bash
rmdir scripts launch
```

删除空目录，再回到 `~/catkin_ws/src` 重新执行 `catkin_create_pkg`，最终在正确功能包下完成创建。

**解决方法：** 先确认所在路径，再执行与目录结构有关的命令。

### 8.7 Master 中断与多余 listener 节点

在 talker / listener 实验中，我曾遇到：

- `Unable to communicate with master`
- 图中出现多个 listener
- `new node registered with same name`

对应截图如下：

![图42 Master 连接异常](troubleshooting/screenshots/05_master_error.webp)

![图43 多个 listener 同时存在](troubleshooting/screenshots/06_multiple_listeners.webp)

这说明问题主要来自：

1. 某次 `roscore` 被关闭或终端被打断；
2. 旧的 listener 节点没有退出干净；
3. 同名节点注册产生冲突。

**解决方法：**

- 重新启动 `roscore`；
- 重新打开 talker 和 listener；
- 使用 `rostopic info /chatter`、`rosnode list` 检查当前发布者和订阅者；
- 最终只保留一条有效的 `talker → /chatter → listener` 链。

### 8.8 rqt_plot 历史数据干扰

第一次速度测试时，我在中间阶段中断了程序；第二次重新测试后，rqt_plot 没有自动清掉旧数据，因此最终图上出现了一段看起来像“线性下降”的长斜线。

![图44 第一次速度曲线测试中断](troubleshooting/screenshots/07_plot_interrupted.webp)

**解释：** 这条斜线不是速度被程序连续减小，而是两次不连续实验之间的数据点被绘图工具连接起来了。

**解决方法：**

- 结合终端日志判断真正的速度阶段；
- 重点读取第二次完整实验对应的右侧数据段；
- 写报告时明确说明该长斜线的来源，避免误读。

---

## 9. 总结与心得

本周实验让我从“会运行命令”进一步走向“理解系统与 ROS 的运行逻辑”。

### 9.1 技术层面收获

1. **Linux 基础命令**：熟悉了文件操作、递归检索、后台进程、终止进程等最常用命令。
2. **Python 基础编程**：完成了最简单的输出与整数输入求和，为后续 ROS Python 节点打下基础。
3. **ROS 安装与环境配置**：理解了软件源、环境变量、`rosdep`、`roscore` 的作用。
4. **Catkin 工作空间**：理解了 `src / build / devel` 的分工，以及功能包与脚本的组织方式。
5. **发布订阅机制**：通过 talker / listener 直观理解消息通信模型。
6. **Turtlesim 控制**：把字符串通信进一步转化为机器人速度控制，更接近机器人系统的实际应用。
7. **命名空间与多实例**：理解了 launch 和 namespace 在隔离多机器人系统中的作用。
8. **可视化分析**：学会使用 `rqt_graph` 看拓扑、使用 `rqt_plot` 看控制指令变化。

### 9.2 过程层面收获

这次实验最重要的一点不是“第一次就做对”，而是学会了如何从报错信息中定位问题：

- 依赖错误时先查软件源；
- 下载错误时先看是 IPv4 还是 IPv6；
- ROS 包找不到时先想是否更新了索引；
- 节点图异常时先检查是否有旧节点残留；
- 曲线异常时不能只看图，还要结合日志分析。

这也让我意识到，实验报告不应只写“成功结果”，还应记录“失败—定位—修复”的过程，因为这才更接近真实工程实践。

### 9.3 与后续方向的联系

我目前在实验室接触自动驾驶方向的内容，后续无论是雷达数据处理、SLAM 还是机器人感知系统，都会涉及：

- Linux 开发环境；
- Python / C++ 编程；
- ROS 节点通信；
- 多进程调试；
- 话题、消息和可视化工具。

因此，这一周的内容虽然看起来基础，但实际上是后续机器人与自动驾驶开发的必要起点。

---

## 10. 成果索引

| 任务 | 主要交付内容 |
|---|---|
| Task 1 | [文件操作、grep、apt、进程管理截图](task1/screenshots/) |
| Task 2 | [hello.py](task2/hello.py)、[sum.py](task2/sum.py)、[截图](task2/screenshots/) |
| Task 3 | [ROS 安装、环境变量、rosdep、roscore 截图](task3/screenshots/) |
| Task 4 | [功能包与节点脚本](task4/beginner_tutorials/)、[构建与通信截图](task4/screenshots/) |
| Task 5 | [draw_circle.py](task5/draw_circle.py)、[Turtlesim 实验截图](task5/screenshots/) |
| Bonus | [multi_turtle.launch](bonus/multi_turtle.launch)、[velocity_test.py](bonus/velocity_test.py)、[多实例与可视化截图](bonus/screenshots/) |
| Troubleshooting | [软件源、IPv4、Master、rqt_plot 等试错截图](troubleshooting/screenshots/) |

---

## 参考资料

1. 教师提供的《Week2任务要求》；
2. [ROS Noetic Wiki](http://wiki.ros.org/noetic)；
3. [ROS APT Source 项目页面](https://github.com/ros-infrastructure/ros-apt-source)；
4. [Python 官方教程](https://docs.python.org/3/tutorial/)。
