# Week3 提交包检查说明

## 已整理并包含
- `team3_陈虹宇_week3_craft.md`：craft 版本实验报告
- `images/`：31 张实验截图
- `srv/AddTwoInts.srv`
- `scripts/`：两个 Python Service 节点、动态 TF 与静态 TF 脚本
- `package.xml` 与 `CMakeLists.txt`
- `urdf/week3_car.urdf`
- `worlds/week3.world`
- `launch/spawn_week3_car.launch`
- `frames.pdf`：由报告中的 TF 树截图导出的 PDF 展示件
- `bags/week3_car_run.bag`：已补入原始 ROSbag 文件

## ROSbag 文件核对
本次补入的文件为 ROSbag V2.0 格式，已检查文件头、索引记录和消息数据。

| 项目 | 核对结果 |
| --- | ---: |
| 文件大小 | 11,101,267 bytes（约 10.6 MB） |
| `rosbag info` 截图显示时长 | 1:37s（97s） |
| 录制消息时间戳跨度 | 约 97.8s |
| 消息总数 | 108,659 |
| `/clock` | 97,804 |
| `/cmd_vel` | 1,073 |
| `/odom` | 4,891 |
| `/tf` | 4,891 |
| 数据块 | 13 个，未压缩 |

四个话题的消息数合计为 108,659，与报告中的统计一致。文件 SHA-256：

```text
c7b732fc649dc98c6e9d007496af32e45b72a7a3986e531bdd03b369bf35f7c1
```

## 尚需留意的材料来源说明
1. `frames.pdf` 是根据报告中的 `view_frames` 结果截图导出的展示 PDF；若 Ubuntu 虚拟机中仍保留原始 `view_frames` PDF，建议优先替换。
2. 本包内 `scripts/`、URDF、launch、`package.xml` 和 `CMakeLists.txt` 是根据现有报告与终端截图整理/重建的提交副本，不等同于从虚拟机直接复制的原始工作区文件。静态语法与 XML 检查通过，但未在本环境中运行 ROS Noetic/Gazebo 实机验证。
3. ROSbag 是用户本次提供的原始二进制文件，已直接放入 `bags/week3_car_run.bag`，没有生成替代数据。
