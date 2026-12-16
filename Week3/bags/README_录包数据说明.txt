ROSbag 原始录包文件说明

文件：week3_car_run.bag
格式：ROSbag V2.0
文件大小：11,101,267 bytes（约 10.6 MB）
SHA-256：c7b732fc649dc98c6e9d007496af32e45b72a7a3986e531bdd03b369bf35f7c1

从文件内部索引读取到的话题及消息数量：
- /clock：97,804
- /cmd_vel：1,073
- /odom：4,891
- /tf：4,891
- 合计：108,659

录制时间戳跨度约 97.8 秒；原始 rosbag info 截图显示 duration 为 1:37s（97s）。
文件包含 13 个未压缩数据块。消息计数与报告和 rosbag info 截图一致。

在 ROS Noetic 环境中可检查：
  rosbag info bags/week3_car_run.bag

回放：
  rosparam set /use_sim_time true
  rosbag play --clock bags/week3_car_run.bag
