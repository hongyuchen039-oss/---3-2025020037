本压缩包包含 Week2 Markdown 草稿报告、真实实验截图及按本次对话中使用的代码重建的源文件。截图均从用户上传的真实图片转换为 PNG，未改动图中数据。

提交前建议以 Ubuntu 中实际源文件替换相应副本，尤其是 task4/beginner_tutorials 中的 CMakeLists.txt 和 package.xml（本包中为便于复现的精简配置，不是虚拟机原始生成文件，package.xml 中 maintainer 为示例）。Python 和 launch 源码依据本次实际操作指导重建，未连接虚拟机读取磁盘文件。

如需复现实验：将 beginner_tutorials 放入 ~/catkin_ws/src，再把 task5/draw_circle.py 和 bonus/velocity_test.py 复制到其 scripts/，把 bonus/multi_turtle.launch 复制到其 launch/。设置 Python 脚本执行权限并运行 catkin_make、source devel/setup.bash。

按老师要求，将 Week2 整个目录放入本组 GitHub 仓库。本次报告按草稿命名为 team3_陈虹宇_week2_draft.md；最终提交时按教师要求使用 team_陈虹宇_week2_final.md。无需提交 build、devel 等编译缓存。最终速度曲线截图保留历史采样，报告已说明。
