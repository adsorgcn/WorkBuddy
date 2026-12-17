# iLang DSH 工具包（WorkBuddy 专家）

iLang DSH 工具包本来是给 DeepSeek Harness 用的一键包：一个本机文件夹就是记忆体，画像、一文件一记忆、交接单、账本。这个专家把同一套东西装进 WorkBuddy，装在同一个文件夹里，新任务第一句汇报上次做到哪。

- 装：对专家贴一句「帮我装 iLang DSH 工具包，照 https://dsh.ilang.guide/install.md 做。」它先只检测，缺什么一样一样问，点头的才装，都从官方源，装完 `brain.py check` 要 0 错。
- 回来：新建任务，贴一句「进我的记忆体，看看上次到哪了。」
- 不做：不上传，不替你注册，不把钥匙写进文件，这里不装 DeepSeek Harness 的插件。
- 核对：装完贴「照 https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/CHECK.ilang.md 核对，回一行加一张表。」标答在 `CHECK.ilang.md`，Linux 实测，Windows 与 macOS 走标答，用户端 AI 自验。

两个技能：`dsh-install`（安装书，从 https://dsh.ilang.guide/install.md 改给 WorkBuddy）、`mem-forever`（记忆体本体，正文逐字镜像自 https://github.com/adsorgcn/DeepSeekHarness ，钉在 SOURCE.json）。

专家工作链：

`#iml/0.6/ba5fde00dd69 GT@SR PS@US SV@DSgr=date CK $`

国内版网页说明在 https://ilang.cn/guide/dsh/ ，国际兜底 https://dsh.ilang.guide/ 。
