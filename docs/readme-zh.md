# Blind Commander by Nemoviz

用于 Total Commander 的 JAWS 脚本和 NVDA 插件。

## 这是什么

JAWS 脚本和 NVDA 插件，让 Total Commander 可以完全用读屏软件操作。它们适用于任何界面语言的 Total Commander 及其默认设置，不会更改 Total Commander 的设置。

脚本和插件的工作方式相同，使用相同的按键。按键不同之处，手册会分别为每种读屏软件列出。

## 提供什么

- 文件面板：箭头键只朗读项目名称，其他数据在 Alt+1 到 Alt+9 上。标记总能听到。
- 文件夹标签、标签列表和文件夹历史：您总是知道自己在哪个标签、在什么位置。
- Total Commander 的对话框：问题和确认在打开时立即朗读，整个对话框可用一个快捷键朗读。
- 复制、移动和删除：按需朗读进度，并每 25 秒朗读一次，不会不停地报百分比。
- Lister (F3)：查看模式、搜索和文件中的位置。
- 比较文件内容、同步文件夹和批量重命名：可以朗读，并且各自都能在虚拟窗口中查看整个结果的概览（Alt+Shift+V）。
- 原本没有名称的控件现在有了真正的名称，只有少数例外。

## 需要什么

- Total Commander 11，64 位。脚本和插件基于此版本制作；更早的版本风险自负。
- JAWS：JAWS 2025 或更高版本。
- NVDA：NVDA 2026.1 或更高版本，更早的版本风险自负。插件也适用于 32 位 Total Commander。

## 安装

安装程序提供三个复选框：JAWS、NVDA 和 Total Commander 推荐设置，可以安装其中一项、两项或全部。对于 JAWS，它会找到已安装的 JAWS 2025 及更高版本，并将脚本放入每个版本。对于 NVDA，它把插件交给 NVDA，由 NVDA 按常规方式安装。推荐设置是可选的：先显示更改列表，现有设置文件会保存为副本。

使用 NVDA：此插件不能与其他 Total Commander 插件同时使用。安装前请禁用或删除它们。

## 语言

读屏软件从 Total Commander 获取并朗读的内容跟随 Total Commander 的语言。脚本和插件自己的消息有 21 种语言：Total Commander 自带的 19 种语言，加上克罗地亚语和塞尔维亚语。

- 使用 JAWS：在 Quick Settings（Insert+V）中选择消息语言。
- 使用 NVDA：消息跟随 NVDA 的语言。

## 帮助

- 使用 JAWS：Insert+F1 提供当前位置的帮助，Insert+H 列出脚本按键，快速按两次 Insert+F1 打开完整手册。
- 使用 NVDA：插件帮助在插件管理中，按键在 NVDA 的 选项、按键与手势、Total Commander 类别中更改。

完整手册：[manual-zh.md](manual-zh.md)。

## 联系我们

Total Commander 插件的对话框大多是读屏软件能自行朗读的普通 Windows 窗口。如果您遇到 Total Commander 或插件中无法朗读的部分，请[联系我们](mailto:support@nemoviz.org)。

## 作者和许可证

设计和项目：Nemoguća vizija。编程：Claude (Anthropic)。

JAWS 脚本：MIT 许可证。NVDA 插件：GPL-2.0 许可证。
