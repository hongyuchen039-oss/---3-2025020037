# Week 4 实验报告：由激光测距计算车体坐标

| 项目 | 内容 |
|---|---|
| 姓名 | 陈虹宇 |
| 学号 | 2025020037 |
| 小组 | Group 3 |
| 实验日期 | 2026 年 12 月 21 日 |
| 整理与验证日期 | 2026 年 12 月 24 日 |
| 实习项目 | 基于小车的二维激光雷达建图与定位 |

## 一、实验目标与环境

本周按照 Week 04《由激光测距计算车体坐标》任务书，完成三个核心任务：从直角墙面场景生成并过滤一帧二维激光扫描；将有效测距投影到雷达坐标系并核对墙线；根据雷达相对车体的安装平移和偏航角，将射线起点与命中点转换到 `base_link`，再通过逆变换检查结果。

实验在 Ubuntu 20.04.6 LTS 中完成，Python 版本为 3.8.10，NumPy 为 1.17.4，Matplotlib 为 3.1.2。终端检查确认 `python3` 路径为 `/usr/bin/python3`。测距、过滤和坐标变换主要使用 Python 标准库，墙体绘图使用 NumPy 与 Matplotlib。

![实验环境版本检查](images/evidence/01_environment_check.webp)

*图 1　Ubuntu、Python、NumPy 和 Matplotlib 版本检查。*

我在 `~/Week4` 下建立 `scripts/`、`data/`、`results/` 和 `images/`，分别存放实验脚本、输入数据、计算结果和图片。脚本从 Week4 根目录运行，以便按相对路径读取和保存文件。

![Week4 工作目录建立](images/evidence/02_workspace_setup.webp)

*图 2　建立 Week4 工作目录及子目录。*

![Week4 目录结构](images/evidence/03_week4_directory.webp)

*图 3　Week4 工作目录结构。*

## 二、任务 1｜生成并过滤测距

### 2.1 建立直角墙体场景

以 LiDAR 原点为 \(O=(0,0)\)，规定 \(+X\) 向前、\(+Y\) 向左，角度从 \(+X\) 轴开始逆时针增加。场景由两面互相垂直的墙构成：

- 前墙：\(x=a=2.00\text{ m}\)；
- 左墙：\(y=b=2.00\text{ m}\)；
- 墙角：\((2.00,2.00)\text{ m}\)。

扫描参数如下：

| 参数 | 设定 |
|---|---:|
| 坐标系 | `laser` |
| 前墙距离 \(a\) | 2.00 m |
| 左墙距离 \(b\) | 2.00 m |
| 首束角度 | 0° |
| 角度间隔 | 15° |
| 束数及编号 | 7 束，0–6 |
| 有效量程 | 0.10–3.00 m（含边界） |

![墙体尺寸与雷达坐标轴](images/01_wall_geometry.png)

*图 4　前墙、左墙的尺寸标注和雷达原点。*

### 2.2 计算各束到墙面的最近交点

第 \(i\) 束的角度为：

\[
\theta_i=0^\circ+i\times15^\circ
\]

射线上的点满足：

\[
x=r\cos\theta_i,\qquad y=r\sin\theta_i
\]

当 \(\cos\theta_i>0\) 时，前墙候选距离为：

\[
r_x=\frac{a}{\cos\theta_i}
\]

当 \(\sin\theta_i>0\) 时，左墙候选距离为：

\[
r_y=\frac{b}{\sin\theta_i}
\]

程序跳过与墙面平行或方向不满足条件的候选，取射线正方向上最近的交点；两个候选距离相同时判定为墙角命中。没有可用交点时填入 `null`。

| 原始束号 | 角度 | 测距（m） | 命中位置 |
|---:|---:|---:|---|
| 0 | 0° | 2.000000000 | 前墙 |
| 1 | 15° | 2.070552361 | 前墙 |
| 2 | 30° | 2.309401077 | 前墙 |
| 3 | 45° | 2.828427125 | 墙角 |
| 4 | 60° | 2.309401077 | 左墙 |
| 5 | 75° | 2.070552361 | 左墙 |
| 6 | 90° | 2.000000000 | 左墙 |

每面墙均有至少两个独立的有效命中点。程序将参考系、首束角、角度间隔、最小与最大量程以及测距数组写入 `data/scan.json`。本次 JSON 使用度记录角度；实际计算三角函数时再转换为弧度。

![扫描生成过程与终端输出](images/evidence/05_scan_generation.webp)

*图 5　扫描生成脚本输出的束号、角度、测距及命中墙面。*

### 2.3 制作异常副本并逐束过滤

我从原始扫描复制生成 `data/scan_abnormal.json`，人为设置三种异常值，以单独检查过滤规则：

| 原始束号 | 异常值 | 剔除原因 |
|---:|---:|---|
| 1 | `null` | 缺失测距值 |
| 3 | 3.50 m | 超过最大量程 3.00 m |
| 5 | 0.05 m | 低于最小量程 0.10 m |

过滤程序逐束检查数值是否存在、是否为有限数，以及是否位于闭区间 \([0.10,3.00]\) m 内。两个量程端点均视为有效。程序记录被剔除的原始束号、原始测距值和原因，并且不对剩余束重新编号。

| 数据集 | 总束数 | 有效束数 | 保留的原始束号 | 剔除束数 |
|---|---:|---:|---|---:|
| 原始扫描 | 7 | 7 | 0、1、2、3、4、5、6 | 0 |
| 异常副本 | 7 | 4 | 0、2、4、6 | 3 |

过滤结果保存在 `results/filter_results.json`。例如，异常副本中的 1 号束被剔除后，原 2 号束仍保持束号 2，角度仍为 30°，不会因为数组位置前移而被错误地解释为 15°。

![原始扫描与异常副本过滤结果](images/evidence/06_scan_filtering.webp)

*图 6　原始扫描 7 束均有效；异常副本保留 4 束并记录 3 项剔除原因。*

## 三、任务 2｜计算并核对雷达坐标点

### 3.1 极坐标投影

我重新读取原始 `data/scan.json`，按原始束号恢复每束角度。将角度转换为弧度后，使用：

\[
x_l=r\cos\theta,\qquad y_l=r\sin\theta
\]

计算雷达坐标系中的命中点。程序将结果写入 `results/points_laser.csv`，字段为：

`beam_id,angle_deg,range_m,x_laser_m,y_laser_m`

| 束号 | 角度 | 测距（m） | \(x_l\)（m） | \(y_l\)（m） |
|---:|---:|---:|---:|---:|
| 0 | 0° | 2.000000000 | 2.000000000 | 0.000000000 |
| 1 | 15° | 2.070552361 | 2.000000000 | 0.535898385 |
| 2 | 30° | 2.309401077 | 2.000000000 | 1.154700538 |
| 3 | 45° | 2.828427125 | 2.000000000 | 2.000000000 |
| 4 | 60° | 2.309401077 | 1.154700539 | 2.000000000 |
| 5 | 75° | 2.070552361 | 0.535898385 | 2.000000000 |
| 6 | 90° | 2.000000000 | 0.000000000 | 2.000000000 |

绘图将雷达原点、两面墙、投影点及激光射线放在同一张等比例坐标图中。结果显示 0–3 号束命中前墙或墙角，3–6 号束命中左墙或墙角；45° 的 3 号束落在两墙交点。

![LiDAR 扫描投影等比例图](images/02_laser_projection.png)

*图 7　雷达原点、两面墙、七条激光射线及命中点。*

### 3.2 两面墙各选一束手算核对

按照任务书要求，分别选取前墙上的 2 号束和左墙上的 4 号束进行手算。

**2 号束：前墙命中。**

\[
\theta=0^\circ+2\times15^\circ=30^\circ
\]

\[
r=\frac{2}{\cos30^\circ}\approx2.309401077\text{ m}
\]

\[
(x_l,y_l)=(r\cos30^\circ,r\sin30^\circ)
\approx(2.000000000,1.154700538)\text{ m}
\]

前墙方程为 \(x=2\)，因此墙线偏差为：

\[
|x_l-2|\approx2.09\times10^{-10}\text{ m}
\]

**4 号束：左墙命中。**

\[
\theta=0^\circ+4\times15^\circ=60^\circ
\]

\[
r=\frac{2}{\sin60^\circ}\approx2.309401077\text{ m}
\]

\[
(x_l,y_l)=(r\cos60^\circ,r\sin60^\circ)
\approx(1.154700539,2.000000000)\text{ m}
\]

左墙方程为 \(y=2\)，因此墙线偏差为：

\[
|y_l-2|\approx2.09\times10^{-10}\text{ m}
\]

程序对全部七束点计算其到两面墙中对应墙线的最小偏差，最大墙线偏差为 \(2.0914\times10^{-10}\) m，小于任务书规定的 0.001 m。结果保存在 `results/points_laser.csv`。

![雷达点投影运行截图](images/evidence/07_laser_projection.webp)

*图 8　投影脚本终端输出和生成的等比例图。*

## 四、任务 3｜生成车体坐标下的射线

### 4.1 标注雷达安装参数

我在 `base_link` 下设置雷达安装参数：

| 参数 | 数值 |
|---|---:|
| 父坐标系 | `base_link` |
| 子坐标系 | `laser` |
| 安装平移 \(t_x\) | 0.20 m |
| 安装平移 \(t_y\) | 0.10 m |
| 非零偏航角 \(\phi\) | 15° |

参数保存在 `data/installation.json`。雷达坐标点转换到车体坐标时，先旋转，再平移：

\[
\begin{bmatrix}x_b\\y_b\end{bmatrix}
=
\begin{bmatrix}
\cos\phi&-\sin\phi\\
\sin\phi&\cos\phi
\end{bmatrix}
\begin{bmatrix}x_l\\y_l\end{bmatrix}
+
\begin{bmatrix}0.20\\0.10\end{bmatrix}
\]

展开为：

\[
x_b=x_l\cos\phi-y_l\sin\phi+0.20
\]

\[
y_b=x_l\sin\phi+y_l\cos\phi+0.10
\]

雷达原点 \((0,0)\) 转换后为 \((0.20,0.10)\) m，因此车体坐标系中的每条射线均从该点出发。转换后的起点和命中点写入 `results/points_base.csv`，字段为：

`beam_id,origin_x_m,origin_y_m,hit_x_m,hit_y_m`

![车体坐标系中的 LiDAR 射线](images/03_base_rays.png)

*图 9　车体原点、雷达安装点、转换后的射线和墙面。*

### 4.2 核对两张点表的束号和行数

程序回读 `points_laser.csv` 与 `points_base.csv`，核对束号顺序及数据行数：

| 核对项 | 雷达坐标表 | 车体坐标表 |
|---|---:|---:|
| 数据行数 | 7 | 7 |
| 束号顺序 | 0–6 | 0–6 |

两张表的束号和行数一致，检查结果为 `PASSED`。

### 4.3 逆向变换核对

选取 2 号束。其雷达坐标为约 \((2.000000000,1.154700538)\) m，车体坐标命中点为约 \((1.832993162,1.732993161)\) m。

反算时先减去安装平移：

\[
\Delta x=x_b-0.20,\qquad\Delta y=y_b-0.10
\]

再按负偏航角旋转：

\[
x_l'=\Delta x\cos\phi+\Delta y\sin\phi
\]

\[
y_l'=-\Delta x\sin\phi+\Delta y\cos\phi
\]

使用欧氏距离计算反算误差：

\[
e=\sqrt{(x_l'-x_l)^2+(y_l'-y_l)^2}
\]

2 号束反算误差为 \(4.91\times10^{-10}\) m；七束最大反算误差为 \(5.47\times10^{-10}\) m，小于 0.001 m。逐束误差和检查结果保存在 `results/verification.json`。

![车体坐标变换终端与绘图](images/evidence/08_base_transform.webp)

*图 10　车体坐标变换、束号与行数检查、逆变换结果。*

## 五、参数调整与复测

完成任务 3 后，我进行一次参数复测：将雷达偏航角从 15° 调整为 30°，同时保持安装平移 \((0.20,0.10)\) m 和原始扫描数据不变。

**调整理由：** 保持扫描数据和平移量不变，只改变偏航角，可以单独观察雷达安装方向变化对车体坐标命中点的影响，并检查变换与反算过程是否仍然成立。

| 核对项 | 调整前：15° | 调整后：30° |
|---|---:|---:|
| 有效点数 | 7 | 7 |
| 雷达原点（m） | (0.20, 0.10) | (0.20, 0.10) |
| 0 号束命中点（m） | (2.131852, 0.617638) | (1.932051, 1.100000) |
| 2 号束命中点（m） | (1.832993, 1.732993) | (1.354701, 2.100000) |
| 最大反算误差（m） | \(5.47\times10^{-10}\) | \(6.10\times10^{-10}\) |

复测前后均保留 7 个点，雷达安装原点不变，命中点随偏航角变化。两组最大反算误差均低于 0.001 m。复测坐标保存于 `results/retest_comparison.csv`，汇总值保存于 `results/retest_summary.json`。

![15° 与 30° 偏航角复测对比](images/04_yaw_comparison.png)

*图 11　保持平移和扫描不变，比较两种偏航角下的车体坐标投影。*

![偏航角复测终端截图](images/evidence/09_yaw_retest.webp)

*图 12　复测脚本输出的两组坐标及反算误差。*

## 六、问题处理与补充验证

### 6.1 绘图窗口占用终端

运行绘图脚本后，终端有时没有立即出现新的命令提示符。检查后发现程序停留在 Matplotlib 的 `plt.show()`，正在等待图窗关闭。关闭 Figure 窗口后终端恢复，我再检查图片保存路径和脚本输出。后续按“运行脚本—检查图像—关闭图窗—执行下一项”的顺序操作。

### 6.2 异常过滤后的束号对应

异常副本中 1 号束缺失，过滤后数组长度减少。如果直接使用过滤后数组的位置恢复角度，会造成束号和角度错配。因此，过滤结果保留原始束号，后续投影也始终根据原始扫描下标恢复角度。

### 6.3 补充独立几何验证

在完成任务书规定的三个任务后，我额外运行 `scripts/task5_independent_check.py`，从输入 JSON 和两张 CSV 重新读取数据，独立核对雷达原点、坐标投影、变换结果、射线长度、射线方向，以及 15° 至 30° 复测位移。

该补充脚本设置距离容差为 0.001 m、方向容差为 0.001°。六项检查全部通过（6/6），逐束验证结果保存在 `results/independent_check.json`。

![独立几何验证终端截图](images/evidence/12_independent_validation.webp)

*图 13　独立验证脚本输出 6/6 项通过。*

这里约 \(10^{-10}\) m 的误差是理想化模拟数据经过三角函数运算和小数精度保存后的数值误差，不代表真实 LiDAR 具有纳米级测距精度。本实验验证的是几何计算和坐标变换流程。

## 七、实验结果与结论

本周完成任务书要求的三个核心任务：

1. 建立前墙 \(x=2.00\) m、左墙 \(y=2.00\) m 的直角场景，生成 7 束扫描；原始扫描 7 束有效，异常副本剔除 3 束、保留 4 束，原始束号未重新编号。
2. 将 7 束有效测距投影到雷达坐标系，生成 `points_laser.csv`；分别对前墙 2 号束和左墙 4 号束进行手算核对，最大墙线偏差约 \(2.09\times10^{-10}\) m。
3. 设置雷达安装平移 \((0.20,0.10)\) m 和偏航角 15°，生成 `points_base.csv`；两张点表均为 7 行、束号 0–6 一致，最大逆变换误差约 \(5.47\times10^{-10}\) m。

此外，完成偏航角从 15° 到 30° 的参数复测和 6 项独立几何验证，均满足设定容差。

`results/points_base.csv` 保存了每条有效射线在车体坐标系中的起点和命中点，可作为下周沿有效射线更新占用栅格的输入。本周使用的是理想化墙体和模拟测距数据，重点在于理解测距投影、安装外参和坐标变换，并未评估真实传感器噪声或实际建图精度。

## 八、文件结构与复现方法

### 8.1 文件结构

```text
Week4/
├── scripts/
│   ├── task1_wall.py
│   ├── task1_scan.py
│   ├── task1_filter.py
│   ├── task2_projection.py
│   ├── task3_transform.py
│   ├── task4_retest.py
│   ├── task5_independent_check.py
│   └── export_source.py
├── data/
│   ├── scan.json
│   ├── scan_abnormal.json
│   └── installation.json
├── results/
│   ├── filter_results.json
│   ├── points_laser.csv
│   ├── points_base.csv
│   ├── verification.json
│   ├── retest_comparison.csv
│   ├── retest_summary.json
│   └── independent_check.json
├── images/
│   ├── 01_wall_geometry.png
│   ├── 02_laser_projection.png
│   ├── 03_base_rays.png
│   ├── 04_yaw_comparison.png
│   ├── evidence/
│   └── originals/
├── team_陈虹宇_week4_draft.md
├── team_陈虹宇_week4_final.md
├── README.md
├── requirements.txt
└── Week4_SOURCE_CODE.md
```

### 8.2 运行顺序

在 Ubuntu 终端进入 Week4 根目录：

```bash
cd ~/Week4
```

依次运行：

```bash
python3 scripts/task1_wall.py
python3 scripts/task1_scan.py
python3 scripts/task1_filter.py
python3 scripts/task2_projection.py
python3 scripts/task3_transform.py
python3 scripts/task4_retest.py
python3 scripts/task5_independent_check.py
python3 scripts/export_source.py
```

其中 `task5_independent_check.py` 是在三个核心任务完成后的补充验证。绘图脚本运行后，检查保存的图像并关闭图窗，待终端提示符恢复后再执行下一条命令。`export_source.py` 最后生成 `Week4_SOURCE_CODE.md`，汇总源码、输入数据和结果文件，并记录 SHA-256 校验值。

本次完整目录同时保留原始草稿、最终报告、全部实验脚本、输入数据、计算结果、四张图表、过程截图及原始图像。
