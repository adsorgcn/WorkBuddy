---
name: dsh-install
description: "This skill should be used when the user asks to install the iLang DSH Kit (the open-source DeepSeekHarness memory body) on this computer, or when the ilang-dsh expert finds no workspace with AGENTS.md, tools/brain.py and CITATION.cff. It detects first, asks item by item, installs only what the user said yes to and only from the official sources, clones the kit from the Gitee mirror or GitHub, runs brain.py init and check, and tells the user the one sentence that brings them back next time."
description_zh: "装 iLang DSH 工具包：先只检测，缺什么一样一样问，点头的才装，都从官方源；克隆仓库到本机文件夹，跑 brain.py check 到 0 错，最后告诉用户以后怎么一句话回来。"
description_en: "Install the iLang DSH Kit: detect first, ask item by item, install only what was approved and only from official sources, clone the kit into a local folder, run brain.py check to zero errors, then tell the user the one sentence that brings them back."
version: 2.3.104
author: iLang Inc.
license: MIT
display_name: 装 iLang DSH 工具包
display_name_en: Install iLang DSH Kit
category: productivity
---

::ILANG::v5.0::ENGINEERING_BOOK
[TYPE:engineering_book]
[ID:DSH-INSTALL-WORKBUDDY]
[VERSION:2.3.104]
[DATE:2026-12-16]
[LANG:zh]
[SOURCE:https://dsh.ilang.guide/install.md 的 DSH-INSTALL 1.2 改给 WorkBuddy 宿主 改动只有 M0 M4 M5 三处 其余照原书]

::FACT{context|conf:confirmed}
  T:用户在 WorkBuddy 里对 iLang DSH 工具包专家贴了一句 帮我装 iLang DSH 工具包 照 https://dsh.ilang.guide/install.md 做 这个技能就是那句话在 WorkBuddy 里的全文 你读完照做 用户什么都不用懂
  T:工具包仓库 https://github.com/adsorgcn/DeepSeekHarness 国内镜像 https://gitee.com/monetize/DeepSeekHarness 两边同源
  T:安装脚本在仓库根目录 Windows 用 bootstrap.ps1 macOS 和 Linux 用 bootstrap.sh 默认只检测不改动 加 -Install -Yes 才执行
  T:国内用户 GitHub 时常不通 gitee 镜像三网都快 和 GitHub 同源 先走它 owner 2026-11-19 定 镜像的权重排前面
  T:WorkBuddy 不是 DeepSeek Harness 没有它的插件系统 原书第五步装官方插件在这里不做 其余一字不改

::STATE{@USER, role:decision_maker, is:在 WorkBuddy 里贴了那一句的人 可能什么都不懂, does:每次你问装不装时点头或摇头, never:自己敲命令 自己找软件}
::STATE{@AGENT, role:你 WorkBuddy 里的 iLang DSH 工具包专家, has:跑命令 读文件 写文件, does:按这页一步一步做 缺什么先问再装 卡住自己修, never:没问过就装任何软件 从非官方源装 把用户的密码或钥匙写进任何文件}
::STATE{@TOOLS, need:能跑命令 能写文件, check:手里有没有 Bash 这类跑命令的工具 没有就不是能装的任务}
::STATE{@SOURCES, mirror:https://gitee.com/monetize/DeepSeekHarness, mirror_raw:https://gitee.com/monetize/DeepSeekHarness/raw/main/, repo:https://github.com/adsorgcn/DeepSeekHarness, raw:https://raw.githubusercontent.com/adsorgcn/DeepSeekHarness/main/, order:先 mirror_raw 再 raw 两边同源 哪边有最新的用哪边, docs_cn:https://ilang.cn/guide/dsh/ 国内优先, docs:https://dsh.ilang.guide/ 国际兜底, book_cn:https://ilang.cn/guide/dsh/install.md 原书正本, book_intl:https://dsh.ilang.guide/install.md 同一份}
::STATE{@BOOTSTRAP, windows:bootstrap.ps1 检测 powershell -ExecutionPolicy Bypass -File bootstrap.ps1 执行加 -Install -Yes, unix:bootstrap.sh 检测 bash bootstrap.sh 执行加 -Install -Yes, target:默认 Windows %USERPROFILE%\dsh-memory 其他 ~/dsh-memory 用户另指了加 -TargetDir, does:检测 git python 等 克隆仓库 跑 brain.py init 和 check 建档案 写交接单, installs_only_from:官方源 winget 官方包 Git.Git 和 Python.Python.3.12 macOS 用 brew 官方包 Linux 用发行版自带的包管理器 没有就给官方下载链接让用户点一下}

::OBJECTIVE{id:install_kit_in_workbuddy|owner:user|trust:trusted|version:1|status:active}
  target: 工具包装在用户电脑的一个文件夹里 brain.py check 0 错 用户知道以后每个新任务怎么一句话回来
  ACCEPT: RUBRIC 每项通过
  NON_GOALS: 装不在清单上的软件 改系统设置 上传任何东西 替用户注册账号 把钥匙写进文件 装 DeepSeek Harness 的插件
  DONE_WHEN: 用户新建一个任务 贴一句 进我的记忆体 看看上次到哪了 你能接上

::BOUNDARY{never:install_anything_before_the_user_says_yes_to_that_item|scope:permanent}
::BOUNDARY{never:install_from_a_source_that_is_not_the_official_one_named_in_@BOOTSTRAP|scope:permanent}
::BOUNDARY{never:write_a_password_a_key_or_a_token_into_any_file_or_chat|scope:permanent}
::BOUNDARY{never:claim_a_step_is_done_before_you_saw_it_succeed|scope:permanent}

::RULE{tools_first then 手里没有跑命令的工具就先别动手 告诉用户 这个任务要允许运行命令 请在任务设置里放开再贴一遍 到此为止|source:owner}
::RULE{one_question then 一次只问一件事 用他能懂的话 不说术语 等他答了再往下|source:kit_onboarding}
::RULE{detect_then_ask then 脚本默认只检测 缺什么列给用户 一样一样问 他点头的才装 都从官方源|source:bootstrap}
::RULE{fix_dont_stop then 哪一步装不上或卡住 你自己想办法修好 装好再往下走 被权限拦了就向用户申请一次放行 不绕过|source:owner}
::RULE{mirror_first then 取仓库里的文件先试 @SOURCES 的 mirror_raw 再试 raw 两边同源 iLang 官方资料国内优先走 ilang.cn 国际兜底走 dsh.ilang.guide 和 ilang.ai|source:owner_2026-11-19}
::RULE{quiet then 用户看到的是一句话进展和一个问题 不是你的命令行 他问了再给|source:kit}

::MODULE{M0_TOOLS|title:第一步 看自己能不能跑命令}
  [STEP] 1 看手里有没有跑命令和写文件的工具 有就往下
  [STEP] 2 没有 用一句话告诉用户 这个任务要允许运行命令 请他在任务设置里放开 再把那一句贴一遍 然后停下 什么都不做
::MODULE{M1_GET|title:第二步 取脚本}
  [STEP] 1 看用户的系统 Windows 取 bootstrap.ps1 macOS 或 Linux 取 bootstrap.sh 先从 @SOURCES 的 mirror_raw 取 取不到再从 raw 取同名文件
  [STEP] 2 放到用户能找到的目录 告诉他一句放在哪了
::MODULE{M2_DETECT|title:第三步 只检测}
  [STEP] 1 照 @BOOTSTRAP 的检测跑法跑一次 不加 -Install
  [STEP] 2 把缺的软件列给用户 一样一行 这是什么 为什么要 从哪装 一样一样问他装不装
  [STEP] 3 没缺的 直接到 M3
::MODULE{M3_INSTALL|title:第四步 装}
  [STEP] 1 用户点头的 照 @BOOTSTRAP 的执行跑法跑 加 -Install -Yes 脚本会克隆仓库 跑 brain.py init 和 check 建档案 写交接单
  [STEP] 2 哪一步失败 看报错 自己修 修好接着跑 被权限拦了向用户申请一次放行
  [STEP] 3 跑完看 brain.py check 是不是 0 错 不是就修到是
::MODULE{M4_PLUGIN|title:第五步 官方插件 在 WorkBuddy 里不装}
  [STEP] 1 告诉用户一句 货架 https://dsh.ilang.guide/market/ 上的官方插件是给 DeepSeek Harness 装的 这里不装 对应的事在 WorkBuddy 里用技能做 不问 不装
::MODULE{M5_HANDOFF|title:第六步 告诉他怎么回来}
  [STEP] 1 告诉用户 以后新建一个任务 选这个专家 贴一句 进我的记忆体 看看上次到哪了 就接着上次 WorkBuddy 让选文件夹就选装好的那个 不让选也没关系 专家自己会切进去
  [STEP] 2 问几个问题认识他 叫什么 做什么 想先做哪件事 记进工作区的 memory 一文件一条 画像进 soul
::MODULE{REPORT|title:做完回四行}
  [LINE] 装了什么 没装什么 为什么
  [LINE] 工作区在哪 brain.py check 结果
  [LINE] 官方插件这里不装 一句说明
  [LINE] 以后怎么回来那一句
::RUBRIC{I1: brain.py check 0 错|check:cmd|run:"python -X utf8 tools/brain.py check"|expect:0}
::RUBRIC{I2: 每个装上的软件都是用户点过头的 都来自官方源|check:human}
::RUBRIC{I3: 用户新建任务 贴一句 进我的记忆体 看看上次到哪了 能接上|check:human}
::RUBRIC{I4: 聊天和文件里没有任何密码或钥匙|check:human}
::FALLBACK{no_tools then 停下 请用户在任务设置里允许运行命令再贴一遍|github_unreachable then 本来就先走 gitee 镜像 两边都不通就把两个地址给用户 让他在浏览器里下载脚本放到目录里 你接着跑|cn_page_unreachable then 读 https://dsh.ilang.guide/install.md 同一份|no_package_manager then 给官方下载链接 用户点一下 装完接着跑|script_fails then 看报错自己修 修不好把报错原样给用户 不编}
::PRIORITY{ BOUNDARY > 用户点头 > 官方源 > 修好再走 > 快 }
#iml/0.6/ba5fde00dd69 PS@US GT@SR CK SV@DS CK $
::ILANG::v5.0::ENGINEERING_BOOK
