Week3 Team 3 — craft 整理包

目录内容：
- team3_陈虹宇_week3_craft.md：实验报告（craft 版本）
- images/：31 张实验截图
- srv/：AddTwoInts.srv
- scripts/：两个 Service 节点、动态 TF 与静态 TF 脚本
- package.xml、CMakeLists.txt：Week3 所需 Catkin 配置副本
- urdf/week3_car.urdf：四轮车模型
- worlds/week3.world：Gazebo 世界
- launch/spawn_week3_car.launch：加载世界并生成小车
- frames.pdf：根据报告中 view_frames 结果截图导出的 PDF 展示件
- bags/week3_car_run.bag：本次补入的原始 ROSbag 二进制录包文件

ROSbag 数据核对：
- ROSbag 格式：V2.0
- 文件大小：11,101,267 bytes（约 10.6 MB）
- rosbag info 显示时长：1:37s（97s）
- 消息总数：108,659
- /clock：97,804 条
- /cmd_vel：1,073 条
- /odom：4,891 条
- /tf：4,891 条

重要说明：
本包中的代码和配置文件是依据报告与截图整理/重建的提交副本；静态 Python 语法和 XML 解析检查通过，但没有在本环境中运行 ROS Noetic/Gazebo。frames.pdf 是根据报告中的 view_frames 结果截图导出的展示件；如果 Ubuntu 虚拟机中仍保留原始 frames.pdf，建议优先使用原始文件替换。详见 SUBMISSION_STATUS.md。
