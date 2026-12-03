# Week1 实验报告
### 仓库地址：https://github.com/hongyuchen039-oss/BIUH-Internship-Group3
**实验主题：双系统安装与 C++ 开发环境搭建**

| 基本信息 | 内容 |
| --- | --- |
| 姓名 | 陈虹宇 |
| 学号 | 2025020037 |
| 小组 | 第3组（Group 3） |
| 实习项目 | 基于小车的二维激光雷达的建图与定位 |
| 周次 | Week 1 |

## 1. 实验任务

### 1.1 实验目标

本周按照任务书开展以下学习与实践，为后续二维激光雷达建图与定位项目建立开发基础：

1. 使用 Ubuntu 20.04.6 LTS 安装镜像完成 Ubuntu 安装、手动分区与 GRUB 双系统引导菜单配置。
2. 配置 VSCode 与 C++ 开发环境，编译并运行 Hello World。
3. 排查启动、网络及软件安装过程中遇到的问题。
4. 使用 Git 完成仓库初始化、文件暂存、本地提交和远程推送。
5. 使用 Markdown 编写实验报告，记录操作步骤、实验截图、故障排查及总结。

### 1.2 实验环境

| 项目 | 实际情况 |
| --- | --- |
| 操作系统 | Windows 11；初始安装镜像 Ubuntu 20.04.6 LTS（amd64），后续版本显示为 Ubuntu 22.04.5 LTS |
| 设备 | Lenovo ThinkBook 16p G6 系列 |
| 系统用户 / 桌面 | hongyuchen / GNOME |
| 启动方式 | UEFI，GRUB 双系统引导 |
| 磁盘与安装介质 | YMTC 1 TB NVMe（`/dev/nvme0n1`）；SanDisk 64 GB U 盘；Linux 预留约 80 GiB |
| 启动盘工具 | Rufus 4.16.2445 Portable（GPT / UEFI） |
| 开发环境 | Ubuntu 下的 VSCode 与 C++ |
| 网络环境 | 手机 USB 网络共享、校园网有线以太网 |
| 版本控制 | Windows PowerShell 下的 Git `2.54.0.windows.1`，远程仓库托管于 GitHub |

### 1.3 实验成果

| 实验项目 | 实际成果 |
| --- | --- |
| 安装准备 | 从 D 盘预留约 80 GiB 空间，制作 Ubuntu 20.04.6 LTS 启动盘 |
| Ubuntu 安装与引导 | 完成手动磁盘分区、Ubuntu 安装及 GRUB 双系统启动菜单配置，成功进入 Ubuntu 桌面 |
| 网络连接 | 通过手机 USB 网络共享及校园有线网络恢复联网 |
| 系统版本 | 使用 `lsb_release -a` 检查，显示 Ubuntu 22.04.5 LTS |
| VSCode 与 C++ | 完成 VSCode 安装及 Hello World 程序运行 |
| Git 版本控制 | 完成文件暂存、本地提交及 GitHub 远程推送，首次提交为 `663e6d4` |
| Markdown 报告 | 完成实验过程、现场截图及故障排查记录 |

## 2. 实现过程（含主要步骤与截图）

### 2.1 安装前准备、磁盘空间预留与启动盘制作

#### 2.1.1 Windows 磁盘空间预留

安装前接通电源，保存 Windows 文件，备份重要数据并准备 BitLocker 恢复密钥（不在报告中公开）。在 Windows 磁盘管理中检查内置 SSD 的分区布局。磁盘 0 显示总容量 953.85 GB，C 盘剩余空间较少，而 D 盘剩余空间充足，因此选择从 D 盘压缩空间，保留 Windows 系统分区、EFI 分区及恢复分区。

![Windows 原始磁盘结构](../imgs/01_windows_disk_before.png)

*图 1　压缩前的 Windows 磁盘管理界面。*

具体操作如下：

1. 在 Windows 中按 `Win+R`，输入 `diskmgmt.msc`，打开磁盘管理。
2. 右键 Data (D:) 选择“压缩卷”，检查允许压缩的空间。
3. 根据实际需求预留 80 GiB（81920 MiB），而非使用界面默认的最大可压缩量；完成压缩后保持为未分配空间，不新建 NTFS 卷。

![D 盘压缩卷窗口](../imgs/02_windows_shrink_dialog.png)

*图 2　D 盘压缩卷窗口；247209 MB 为当时显示的最大可压缩量及初始输入值，并非最终压缩量。*

![80 GiB 未分配空间](../imgs/03_windows_disk_after.png)

*图 3　完成压缩后的磁盘管理界面，80.00 GB 未分配空间已预留。*

| 项目 | 压缩前（Windows 界面显示） | 压缩后（Windows 界面显示） |
| --- | ---: | ---: |
| 磁盘 0 总容量 | 953.85 GB | 953.85 GB |
| C 盘 | 500.00 GB | 500.00 GB |
| D 盘 | 451.64 GB | 371.64 GB |
| EFI 分区 | 260 MB | 260 MB |
| 恢复分区 | 1.95 GB | 1.95 GB |
| 未分配空间 | 0 | 80.00 GB |

Windows 磁盘管理界面使用 GB/MB 标示二进制容量；Ubuntu 安装器显示的约 85899 MB 与 80 GiB 预留空间相符。

#### 2.1.2 Rufus 制作 Ubuntu 安装启动盘

按照任务书指定的 Ubuntu 20.04 版本，选择 `ubuntu-20.04.6-desktop-amd64.iso` 镜像，使用 Rufus 4.16.2445 Portable 将其写入标称 64 GB 的 SanDisk U 盘。核对目标设备为 E: 盘而非内置 SSD，确认 U 盘数据已备份后再写入。

初始配置界面曾显示 MBR 与 BIOS 或 UEFI，随后调整为 GPT 与 UEFI（非 CSM），与本机的 UEFI 启动方式相匹配。最终写入参数如下：

| 配置项 | 实际选择 |
| --- | --- |
| 镜像 | `ubuntu-20.04.6-desktop-amd64.iso` |
| 设备 | 64 GB U 盘（E:） |
| 分区类型 | GPT |
| 目标系统 | UEFI（非 CSM） |
| 文件系统 | Large FAT32 |
| 簇大小 | 32 KB |
| 持久分区 | 0（无持久分区） |
| 写入方式 | ISO 镜像模式 |

![Rufus GPT 与 UEFI 参数](../imgs/04_rufus_gpt_uefi.png)

*图 4　Rufus 最终启动盘参数与 Ubuntu 20.04.6 镜像文件。*

点击“开始”，在 ISOHybrid 镜像提示窗口选择 ISO 镜像模式，确认写入。

![选择 ISO 镜像模式](../imgs/05_rufus_iso_mode.png)

*图 5　ISOHybrid 镜像写入模式选择。*

![Rufus 写入进度](../imgs/06_rufus_writing.png)

*图 6　Rufus 正在复制 ISO 文件，截图记录写入过程；后续成功从 U 盘进入安装器验证了启动盘的可用性。*

#### 2.1.3 BIOS 与 UEFI 启动配置

将制作好的 SanDisk 启动 U 盘直连电脑 USB 接口，保留已划分的 80 GiB 未分配空间，不再压缩或格式化 Windows 分区。

通过 Windows 设置 → 系统 → 恢复 → 高级启动 → 疑难解答 → 高级选项 → UEFI 固件设置进入 BIOS；在 Startup → Boot Order 中检查 UEFI 启动项。由于 Windows Boot Manager 排在 USB 启动项前，电脑最初直接进入 Windows。随后使用 F6 将 EFI USB Device 上移，调整启动优先级并保存设置，成功从 Ubuntu 启动盘引导。启动过程中出现的安全策略问题见第 3.2 节。整个过程中保留 UEFI 启动模式，不需要清除 Secure Boot 密钥、重置 TPM 或更改硬盘控制器模式。

![UEFI 启动顺序](../imgs/07_boot_order.jpg)

*图 7　BIOS 中的 UEFI Boot Order 设置界面。*

### 2.2 Ubuntu 安装与磁盘配置

#### 2.2.1 进入安装器并识别硬盘

解决启动安全策略问题后，成功进入 Ubuntu 安装器。本次选择正常安装，暂不下载更新、不安装第三方驱动，待系统启动后再单独配置。选择“其他选项”（Something else）进行手动分区，而非清除整个磁盘。

![安装器软件选项](../imgs/08_installer_options.jpg)

*图 8　Ubuntu 安装器软件选择界面。*

目标盘为 `/dev/nvme0n1`（YMTC 1 TB NVMe），保留现有 EFI、Microsoft 保留分区及 Windows BitLocker 分区。列表开头的 1 MB 空闲区域不是目标安装空间；向下滚动找到实际预留的 85899 MB（约 80 GiB）。

![磁盘分区列表](../imgs/09_partition_overview.jpg)

*图 9　识别已有 Windows 分区与目标磁盘。*

![预留空间及创建分区窗口](../imgs/10_free_space.jpg)

*图 10　选中 85899 MB 空闲空间，打开创建分区窗口。*

#### 2.2.2 创建 Linux 分区

计划将约 8 GiB 分配给 Swap，剩余约 72 GiB 分配给 Ext4 根分区。第一次创建 Swap 时，大小输入未生效，导致整个空闲空间被占用。经第 3.3 节所述修正后，成功建立两个 Linux 分区。

![修正后的分区表](../imgs/11_corrected_partitions.jpg)

*图 11　修正后 p7 为 Ext4 根分区，p6 为 Swap。*

实际分区配置如下（容量为安装器显示值）：

| 分区 | 容量 | 文件系统或用途 | 挂载点 / 处理方式 |
| --- | ---: | --- | --- |
| `/dev/nvme0n1p1` | 约 272–273 MB | EFI 系统分区 / Windows Boot Manager | 复用，不格式化 |
| `/dev/nvme0n1p2` | 16 MB | Microsoft 保留分区 | 保留 |
| `/dev/nvme0n1p3` | 536871 MB | Windows BitLocker 分区 | 保留 |
| `/dev/nvme0n1p4` | 399050 MB | Windows BitLocker 分区 | 保留 |
| `/dev/nvme0n1p5` | 2097 MB | 原有 NTFS（疑似恢复分区） | 保留 |
| `/dev/nvme0n1p6` | 8589 MB | Swap 交换空间 | 初始化，无挂载点 |
| `/dev/nvme0n1p7` | 77309 MB | Ext4 日志文件系统 | `/`，格式化 |

Swap 目标输入值为 8590 MB，最终显示 8589 MB；这一微小差异与分区对齐或显示取整相符。根分区用于存放系统、软件与开发文件，Swap 用于辅助内存管理。

#### 2.2.3 EFI 与磁盘写入核查

打开原 EFI 分区 p1 的编辑窗口，确认类型为 EFI 系统分区且未勾选格式化，取消编辑并保持原分区。引导器设备保留为 `/dev/nvme0n1`，复用现有 EFI 分区，不另建 EFI。

![核查原 EFI 分区](../imgs/12_efi_check.jpg)

*图 12　原 EFI 分区约 273 MB，未选择格式化。*

安装前核对最终写入提示：仅 p7 设置为 Ext4、p6 设置为 Swap，未列出 p1–p5 格式化操作。确认后继续安装。

![最终写入磁盘确认](../imgs/13_write_confirmation.jpg)

*图 13　安装器提示仅初始化新增 Linux 分区。*

#### 2.2.4 账户配置及安装完成

按安装器提示设置时区、计算机名称与账户（实际用户为 `hongyuchen`）；自动登录属于可选设置，不能替代管理员密码。安装结束后按提示重启并在要求移除安装介质时拔出 U 盘。首次启动的图形界面见下图，证明 Ubuntu 已能够进入安装后的桌面环境。

![Ubuntu 首次启动](../imgs/14_first_login.jpg)

*图 14　Ubuntu 首次启动的 Livepatch 配置页面。*

![Ubuntu 桌面及磁盘工具](../imgs/15_ubuntu_disk.jpg)

*图 15　Ubuntu 桌面与磁盘管理工具界面。*

### 2.3 GRUB 双系统引导验证

安装完成后，GRUB 菜单显示 Ubuntu、Windows Boot Manager 等启动项，表明双系统引导菜单已建立。已进入 Ubuntu 并完成后续开发环境配置。

![GRUB 引导菜单](../imgs/16_grub_menu.jpg)

*图 16　Ubuntu 与 Windows 双系统引导菜单。*

### 2.4 网络连接与基础环境配置

安装 VSCode 时发现系统设置中没有 Wi-Fi 选项。为保证开发环境配置能够继续，分别尝试手机 USB 网络共享、校园网有线以太网连接和 USB 外置无线网卡三种方案。前两种方案经实际测试可用，第三种尝试未能提供可用的无线连接。最终使用校园有线网络开展后续系统更新。

![网络连接状态](../imgs/17_network_ethernet.jpg)

*图 17　Ubuntu 网络设置界面，Realtek 以太网显示已连接（1000 Mb/s）；该速率为链路速率，不代表实际互联网下载速度。*

### 2.5 Ubuntu 升级与软件源配置

考虑到 Ubuntu 20.04 与较新硬件之间可能存在兼容性问题，在有线网络连接下进行系统版本升级。通过 `lsb_release -a` 检查，系统版本已显示为 Ubuntu 22.04.5 LTS（Jammy）。升级截图同时显示软件源使用清华大学镜像站及 Ubuntu 安全更新源。升级中出现的软件包依赖错误见第 3.5 节。

本次操作记录中的软件包更新命令为：

```bash
sudo apt update
sudo apt upgrade -y
sudo apt dist-upgrade -y
```

其中 `apt update` 刷新软件包索引，`apt upgrade` 更新已安装的软件包，`apt dist-upgrade` 在处理依赖关系时允许调整软件包集合。它们属于当前发行版内的软件包更新，不等同于跨 Ubuntu 发行版升级。

### 2.6 VSCode 与 C++ 开发环境搭建

#### 2.6.1 VSCode 安装方法调整

最初尝试下载 `.deb` 安装包并进入 `~/Downloads` 目录，但终端提示该路径不存在。随后改用 Microsoft 官方 APT 软件源安装，避免依赖固定的下载目录。相关故障记录见第 3.6 节。

根据操作过程汇总，官方 APT 源安装命令如下：

```bash
sudo apt update && sudo apt install -y wget gpg apt-transport-https
wget -qO- https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor | sudo tee /usr/share/keyrings/vscode.gpg > /dev/null
```

添加软件源：

```bash
echo "deb [arch=amd64 signed-by=/usr/share/keyrings/vscode.gpg] https://packages.microsoft.com/repos/code stable main" | sudo tee /etc/apt/sources.list.d/vscode.list
```

刷新索引并安装：

```bash
sudo apt update && sudo apt install -y code
```

上述方法将 VSCode 纳入 APT 软件包管理，便于后续更新。现有图 19 已证明 VSCode 可以启动并运行程序。

#### 2.6.2 启动与基础配置

在终端输入 `code`，或在 GNOME 应用菜单中搜索 Visual Studio Code，即可启动编辑器。可按需将其添加至收藏夹，方便后续开发。

在 VSCode 扩展面板中搜索 Microsoft 的 C/C++ 扩展（`ms-vscode.cpptools`）。C/C++ 扩展提供代码补全、语法分析与调试支持，并不能代替实际的 C++ 编译器。补充的扩展页面显示 Microsoft 官方 C/C++ 扩展具有“禁用”按钮，证明截图所示 VSCode 环境已经安装并启用了该扩展。

![Microsoft C/C++ 扩展安装状态](../imgs/18_cpp_extension.png)

*图 18　Microsoft C/C++ 扩展页面的已安装状态。*

#### 2.6.3 安装 C++ 编译器

根据操作记录，使用 APT 安装 `g++`：

```bash
sudo apt install g++ -y
```

### 2.7 Hello World 编译与运行验证

#### 2.7.1 源代码

根据实际运行截图整理测试代码如下，源文件同时保存在 `code/hello.cpp` 中：

```cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Hello World" << endl;
    return 0;
}
```

#### 2.7.2 方式一：终端 nano 编辑器

操作过程汇总记录了使用终端编辑器编写程序的方法：

```bash
nano hello.cpp
```

输入上述代码后，按 `Ctrl+O`、回车保存，再按 `Ctrl+X` 退出。随后在源文件所在目录编译并运行：

```bash
g++ hello.cpp -o hello
./hello
```

此方法不依赖图形化 IDE，可单独检查编译器及程序运行情况。

#### 2.7.3 方式二：VSCode 编辑器与集成终端

在 VSCode 中打开或新建 `hello.cpp`，保存文件。按 Ctrl+反引号（数字 1 左侧按键）打开集成终端，并确认当前目录与源文件所在目录一致，再执行：

```bash
g++ hello.cpp -o hello
./hello
```

`g++` 负责将 C++ 源代码编译、链接为可执行文件 `hello`，`./hello` 表示执行当前目录中的该文件。操作过程中出现的可执行文件缺失和链接错误见第 3.7 节。

#### 2.7.4 运行结果

```text
Hello World
```

![C++ Hello World](../imgs/19_cpp_hello_world.jpg)

*图 19　Ubuntu 下 VSCode 中 C++ 程序及运行结果。*

图 19 显示 VSCode 中的 C++ 源代码以及终端输出 `Hello World`，表明本次程序已成功运行。

### 2.8 Git 版本控制与远程仓库提交

为记录实验报告、源代码及过程截图的修改历史，在 Windows PowerShell 中完成 Git 仓库初始化、文件暂存、本地提交和 GitHub 远程推送。

#### 2.8.1 Git 环境检查与仓库初始化

在实验材料所在的仓库根目录检查 Git 版本并配置提交者信息。以下命令中的姓名和邮箱以占位符表示。

```powershell
git --version
git config --global user.name "你的 Git 用户名"
git config --global user.email "你的 Git 邮箱"
git init
git add .
git status
```

终端显示 Git 版本为 `2.54.0.windows.1`。初始化完成后，使用 `git add .` 将实验报告、源代码和过程截图加入暂存区，并通过 `git status` 核对待提交文件（见图 20）。

![Git 初始化与文件暂存](../imgs/25_git_init.png.png)

*图 20　Git 环境配置、仓库初始化与文件暂存。*

#### 2.8.2 本地提交

```powershell
git commit -m "Week 1: Ubuntu dual boot and C++ environment setup"
```

首次提交的短哈希为 `663e6d4`。Git 显示此次提交涉及 27 个文件，新增 490 行文本（见图 21）。

![Git 本地提交](../imgs/26_git_commit.png.png)

*图 21　Git 首次本地提交及统计结果。*

#### 2.8.3 远程推送与结果验证

```powershell
git branch -M main
git remote add origin https://github.com/hongyuchen039-oss/BIUH-Internship-Group3.git
git push -u origin main
git status
git log --oneline
```

将本地分支重命名为 `main`，添加 GitHub 远程仓库 `origin`，再推送并建立跟踪关系。终端显示此次推送写入 4.70 MiB 数据，推送完成后本地 `main` 与 `origin/main` 同步，工作区没有未提交的修改。两者均指向提交 `663e6d4`（见图 22）。

![GitHub 远程推送](../imgs/27_git_push.png.png)

*图 22　GitHub 远程推送结果及本地分支同步状态。*

## 3. 遇到的问题与解决方法

### 3.1 UEFI 启动顺序导致无法从 USB 启动

**故障现象：** 插入 Ubuntu 启动 U 盘后，电脑开机仍自动进入 Windows，未进入预期的 USB 启动环境。

**原因分析：** BIOS 中 Windows Boot Manager 的启动优先级高于 EFI USB Device，固件优先启动了原有 Windows 系统。

**解决措施：** 进入 BIOS 高级设置的 Boot Order 界面，使用 F6 将 EFI USB Device 上移至 Windows Boot Manager 之前，保存配置后重新启动。

**验证结果：** 电脑成功进入 USB 引导流程，原有启动顺序问题得到解决（见图 7）。随后出现新的 SBAT 安全策略错误。

### 3.2 Secure Boot 与 SBAT 安全策略冲突

**故障现象：** 调整启动顺序后，启动过程中出现黑屏、重启及以下报错：

```text
Verifying shim SBAT data failed: Security Policy Violation
Something has gone seriously wrong: SBAT self-check failed: Security Policy Violation
```

![SBAT 报错](../imgs/20_sbat_error.jpg)

*图 23　Ubuntu 启动阶段的 SBAT 安全策略报错。*

**原因分析：** 报错指向引导程序的 SBAT 安全验证失败，推测与启动镜像中的引导组件和当前 Secure Boot 安全策略不兼容有关。

**解决措施：** 在 BIOS 的 Security → Secure Boot 中，将 Secure Boot 设置为 Disabled，保存并重新启动。

![Secure Boot 设置](../imgs/21_secure_boot.jpg)

*图 24　Secure Boot 设置为 Disabled 的配置界面（图中状态仍显示 Enabled，为保存重启前的配置）。*

**验证结果：** 调整后成功进入 Ubuntu 安装环境并继续磁盘分区与安装。此次处理绕过了相关启动安全验证。关闭 Secure Boot 会降低启动阶段的安全保护。

### 3.3 Swap 分区占用全部预留空间

**故障现象：** 第一次创建 Swap 后，p6 显示为 85899 MB，剩余空闲空间为 0 MB，无法继续创建 Ext4 根分区。

![Swap 分区误操作](../imgs/22_swap_error.jpg)

*图 25　首次创建 Swap 时误占全部预留空间。*

**原因分析：** 创建分区窗口的大小仍为默认值，目标 8590 MB 未实际生效；并非硬盘无法识别。

**解决措施：** 在尚未点击“现在安装”时，只删除新建的 p6，恢复未分配空间；重新创建 Swap，使用 Ctrl+A 输入 8590 MB，移出输入框核对数值后确认。再将剩余空间建立为 Ext4，挂载点设为 `/`。整个过程不删除或格式化原 Windows 分区。

**验证结果：** 第 2.2.2 节的最终分区表显示 p6 为 8589 MB、p7 为 77309 MB，且最终写入确认仅列出这两个新增分区。后续已成功启动 Ubuntu。

### 3.4 Wi-Fi 选项缺失与网络替代方案

**故障现象：** 安装 Ubuntu 后，在准备下载 VSCode 时发现系统设置中没有 Wi-Fi 网络选项，无法通过无线网络连接互联网。

**排查过程：** 使用以下命令检查无线设备的阻断状态与 PCI 硬件信息：

```bash
sudo rfkill unblock wifi
rfkill list
lspci -nnk | grep -iA3 network
```

结果显示无线 LAN 的 Soft blocked 与 Hard blocked 均为 no，且 PCI 设备列表中能够检测到 Intel 网络控制器。这说明无线设备并非简单地被软件或硬件开关阻断。

![无线设备排查](../imgs/23_wifi_diagnostics.jpg)

*图 26　使用 rfkill 和 lspci 排查无线网卡。*

**原因分析：** 初步推测较旧的 Ubuntu 内核、驱动程序或固件可能无法充分支持较新的内置无线网卡及 USB 外置网卡。

**替代方案及验证：**

| 方案 | 实施方式 | 实测结果 |
| --- | --- | --- |
| A：手机 USB 网络共享 | 通过数据线连接手机，开启个人热点并共享网络 | 可行 |
| B：校园网有线连接 | 通过以太网接口接入校园网络 | 可行，后续用于系统更新 |
| C：USB 外置无线网卡 | 将外置无线网卡直接接入电脑 USB 接口 | 未解决 Wi-Fi 选项缺失问题 |

**处理结果：** 通过手机 USB 网络共享与校园有线网络恢复互联网连接，成功继续系统更新及开发环境配置（见图 17）。

### 3.5 Ubuntu 版本升级与软件包依赖问题

**故障现象：** 为改善新硬件兼容性，在校园以太网连接下对系统进行版本升级。系统版本已显示为 Ubuntu 22.04.5 LTS，升级结束时报告存在软件包依赖错误。

**原因分析：** 截图显示软件包 `usb-creator-gtk` 与 `usb-creator-common` 的依赖版本不匹配。该问题与升级过程中的软件包状态有关，不能据此断定它是无线网卡故障的根本原因。

![升级及依赖冲突](../imgs/24_upgrade_dependencies.jpg)

*图 27　Ubuntu 22.04.5 LTS 版本验证、软件源及软件包依赖错误。*

**处理过程：** 根据操作记录，针对依赖冲突尝试使用 APT 的依赖修复命令：

```bash
sudo apt --fix-broken install -y
```

升级期间还出现了 `system-crash-notification` 崩溃报告弹窗，以及图 27 所示的 `appstreamcli: symbol lookup error`。这些现象使我进一步认识到发行版升级与软件包依赖关系、共享库版本之间的联系。

**实际成果：** `lsb_release -a` 显示 Ubuntu 22.04.5 LTS，后续成功启动 VSCode 并运行 C++ 测试程序。

### 3.6 VSCode 安装时下载目录不存在

**故障现象：** 最初尝试通过本地 `.deb` 文件安装 VSCode，进入下载目录时出现以下错误（据操作汇总）：

```text
bash: cd: /home/hongyuchen/Downloads: 没有那个文件或目录
```

**原因分析：** 当前用户的下载目录可能采用本地化名称，或尚未创建 `Downloads` 目录，导致 `cd` 命令无法定位该路径。这并不表示 VSCode 本身无法安装。

**解决措施：** 改用第 2.6.1 节的 Microsoft 官方 APT 软件源安装方案，避免依赖本地下载路径。

**验证结果：** 图 19 显示 VSCode 已能够运行并展示 C++ 测试程序。

### 3.7 C++ 编译与运行故障

#### 3.7.1 可执行文件不存在

**故障现象：** 执行 `./hello` 时提示“没有那个文件或目录”。

**原因分析：** C++ 源代码通常需要经过编译和链接才能生成可执行文件。如果尚未编译、编译失败，或者终端不在可执行文件所在目录，均可能出现这一错误。

**解决措施：** 确认终端位于 `hello.cpp` 所在目录，先编译，再运行：

```bash
g++ hello.cpp -o hello
./hello
```

**验证结果：** 最终程序输出 `Hello World`（见图 19）。

#### 3.7.2 VSCode 一键运行时 C++ 标准库链接错误

**故障现象：** 操作汇总记录了一键运行时出现 `undefined reference to 'std::...'` 的链接错误。

**原因分析：** 初步判断构建任务调用了 `gcc` 而非 `g++`，未自动链接 C++ 标准库。

**解决措施：** 优先通过 VSCode 集成终端使用 `g++ hello.cpp -o hello` 完成编译。

**验证结果：** 使用 `g++` 手动编译和运行程序，终端成功输出 `Hello World`（见图 19）。

## 4. 总结与心得

### 4.1 核心知识点理解

通过本周实习，我认识到 UEFI 启动顺序决定固件优先加载的启动设备，而 GRUB 负责提供操作系统选择与引导。Secure Boot 是独立于启动顺序的安全验证机制。手动分区需要先确认目标磁盘、剩余容量、文件系统和挂载点，再核对写入范围。EFI 分区与 Ext4 根分区承担不同功能，Swap 不是普通文件存储空间。Linux 系统识别硬件与正确加载驱动也并非同一件事；需要结合设备信息、阻断状态、驱动和固件等多方面证据进行判断。C++ 程序的成功运行则验证了基础开发环境的可用性。

通过 Git 实践，我理解了工作区、暂存区、本地仓库与远程仓库之间的关系。`git add` 将选定的修改加入暂存区，`git commit` 将暂存内容记录为一次本地提交，`git push` 将本地提交同步到远程仓库。

### 4.2 工程实践与排错经验

本次实践中，遇到启动和网络故障时，我先观察现象、检查相关配置和终端输出，再针对可能原因采取措施。尤其在 Wi-Fi 无法使用时，通过测试三种网络连接方式，找到了可行的替代方案，避免因单一故障阻塞整个开发环境搭建任务。同时，区分了恢复基本联网能力与彻底修复无线网卡问题这两个不同目标。

### 4.3 与小组项目的关联

本周建立的 Linux 与 C++ 开发基础，将服务于后续二维激光雷达数据获取、机器人系统配置、SLAM 建图及定位算法的开发与调试。本次硬件兼容性和网络故障排查也为后续机器人软硬件集成提供了实践经验。

### 4.4 本周实践总结

本周完成了 Ubuntu 安装启动盘制作、Windows 磁盘空间预留、UEFI 启动配置、Linux 手动分区及 GRUB 引导菜单配置。在安装后的 Ubuntu 环境中，通过手机 USB 网络共享和校园有线网络恢复了联网能力，并开展系统更新、VSCode 安装与 C++ 程序编译运行。最终以 `Hello World` 的实际输出验证了基础开发环境的可用性。

本次实践使我对操作系统安装、软件包管理、硬件识别和编译链接形成了更具体的认识，也积累了从故障现象出发、分析原因并采用可行解决方案的工程经验。
