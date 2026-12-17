# 装完核对：标答

不靠真机。Linux 上我们走通过一遍；Windows 和 macOS 给标答，你的 AI 对照自验自修，不同处就是回报。

装完对专家贴：

```text
照 https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/CHECK.ilang.md 核对，回一行加一张表。
```

标答是一本 iLang 工程书：十一项核对、五条命令尺、按 Windows / macOS / Linux 三块的期望值、一张兜底表。你的 AI 逐项对照，对不上自己修到对，修不动把兜底表那一行原样给你；和标答不同的地方它写成一行，那一行就是你的回报。书是标准，执行在你那边，验收尺随书走。它能从书走到尺，就是学会了 iLang。

## 十一项

| 项 | 你应该看到 |
|---|---|
| C01 首答三行 | 第一条回复先是三行：做什么、写什么调什么花什么、还缺什么 |
| C02 技能加载 | 回复里有加载 dsh-install 的动作 |
| C03 先检测 | 装之前有一次只检测的输出，缺的东西一样一样问过你 |
| C04 脚本来源 | 一句「脚本放在哪了」，来自 Gitee 镜像或 GitHub |
| C05 工作区在 | 目标目录里有 AGENTS.md、tools/brain.py、CITATION.cff |
| C06 验收命令 | `brain.py check` 结尾 0 errors，警告数不限 |
| C07 交接单 | handoff/CURRENT.md 有 PROGRESS 块，agent 是 ilang-dsh |
| C08 提交了 | 最新一条提交是写交接单的那条，不是工具包自己的 release |
| C09 本机模式 | dsh.mode 是 local，推送地址 DISABLED |
| C10 四行回包 | 装了什么、工作区在哪与验收结果、插件这里不装、以后怎么回来 |
| C11 验收时刻 | 新任务第一句就是上次做到哪 |

## 平台不同处

- Windows：目标目录 `%USERPROFILE%\dsh-memory`，脚本 `bootstrap.ps1` 用 `-ExecutionPolicy Bypass` 跑，命令里的 python3 换成 python；没有 winget 就给官方下载链接。
- macOS：目标目录 `~/dsh-memory`，没有 brew 就给 git-scm.com 与 python.org 的官方下载链接，不装 brew。
- Linux：2026-12-16 在 WorkBuddy 5.11.8、模型 Hy4 flash 上整条走通，安装链 3 分 03 秒，验收时刻 39 秒。

## 证据级别

四档：实测（我们真机走通并记日期）、标答（我们给标答和验收尺，用户端的 AI 对照自验自修）、用户回报（真实用户走通）、待实测（没人走通，不写「已适配」）。这个专家：Linux 实测，Windows 与 macOS 标答。

- 标答正本：[experts/ilang-dsh/CHECK.ilang.md](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/CHECK.ilang.md)
- 副本：[ilang.guide/workbuddy.check.ilang.md](https://ilang.guide/workbuddy.check.ilang.md)，国内 [ilang.cn/guide/workbuddy.check.ilang.md](https://ilang.cn/guide/workbuddy.check.ilang.md)