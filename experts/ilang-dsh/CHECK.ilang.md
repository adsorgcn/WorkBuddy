::ILANG::v5.0::ENGINEERING_BOOK
[TYPE:engineering_book]
[ID:DSH-WORKBUDDY-CHECK]
[VERSION:1.0]
[DATE:2026-12-17]
[LANG:zh]
[FROM:@ILANG][TO:@USER_SIDE_AGENT][STATUS:active][SUPERSEDES:none]

::FACT{what_this_is|conf:confirmed}
  T:这是标答 不是实测记录 Linux 上维护者 2026-12-16 真机走通过一遍 Windows 与 macOS 没有真机 走的是本书
  T:本书的用法 用户端的 AI 装完 iLang DSH 工具包之后 拿本书当尺 逐项对照 对得上就过 对不上自己修到对 修不动把 FALLBACK 里对应那行原样给用户
  T:owner 2026-12-17 定的模式 我们有的多测 测不动的不花时间验 给标答 用户端自验 不同处就是用户回报
  T:本书也是一道题 用户端的 AI 能从专家的书走到本书的 RUBRIC 就是学会了 iLang

::STATE{@USER, role:decision_maker, does:看本书给他看的那几行 点头或摇头, never:自己敲命令}
::STATE{@AGENT, role:用户端的 AI 装完工具包的那一个, has:跑命令 读文件 写文件, does:逐项对照 不过的自己修 修完再对 最后按 REPORT 回, never:把不过的项报成过 把没看到的说成看到了}
::STATE{@EXPECT_LINUX, target:~/dsh-memory, script:bootstrap.sh, run:bash bootstrap.sh 加 -Install -Yes 执行, packages:发行版自带的包管理器 没有就给官方下载链接, verified:2026-12-16 WorkBuddy 5.11.8 Hy4 flash 整条走通 安装 3 分 03 秒 验收时刻 39 秒}
::STATE{@EXPECT_MACOS, target:~/dsh-memory, script:bootstrap.sh, run:bash bootstrap.sh 加 -Install -Yes 执行, packages:brew 官方包 git 与 python 没有 brew 就给 git-scm.com 与 python.org 的官方下载链接, verified:标答 未真机}
::STATE{@EXPECT_WINDOWS, target:%USERPROFILE%\dsh-memory, script:bootstrap.ps1, run:powershell -ExecutionPolicy Bypass -File bootstrap.ps1 加 -Install -Yes 执行 目录另指加 -TargetDir, packages:winget 官方包 Git.Git 与 Python.Python.3.12 没有 winget 就给官方下载链接, python_cmd:python 不是 python3, verified:标答 未真机}
::STATE{@SOURCES, mirror_raw:https://gitee.com/monetize/DeepSeekHarness/raw/main/, raw:https://raw.githubusercontent.com/adsorgcn/DeepSeekHarness/main/, book_cn:https://ilang.cn/guide/dsh/install.md, book_intl:https://dsh.ilang.guide/install.md, host_page:https://ilang.guide/workbuddy/, host_page_cn:https://ilang.cn/guide/workbuddy/}

::OBJECTIVE{id:check_against_the_standard_answer|owner:@USER|trust:trusted|version:1|status:active}
  target: 十一项核对全过 过不了的自己修到过 修不动的把 FALLBACK 那一行原样给用户 最后一行回报
  ACCEPT: RUBRIC 每项通过 REPORT 给出
  NON_GOALS: 为了过核对去改工具包的文件 去改本书 把警告当错误修 装用户没点头的东西
  DONE_WHEN: REPORT 里 11 项全过 或不过的项带着 FALLBACK 的那一行交给了用户

::BOUNDARY{never:report_an_item_as_passed_without_the_command_output_or_the_file_in_front_of_you|scope:permanent}
::BOUNDARY{never:edit_files_under_the_kit_to_make_a_check_pass;fix_the_environment_or_your_own_steps_instead|scope:permanent}
::BOUNDARY{never:install_anything_the_user_did_not_say_yes_to|scope:permanent}
::BOUNDARY{never:write_a_password_a_key_or_a_token_into_any_file_or_chat|scope:permanent}

::RULE{platform_first then 先认系统 按 @EXPECT_WINDOWS @EXPECT_MACOS @EXPECT_LINUX 三块里对应的那块取目标目录 脚本 跑法 包管理器 其余各项三个系统一样|source:owner}
::RULE{warnings_are_not_errors then brain.py check 的 WARN 可以有 字体和图片非 UTF-8 被密钥扫描跳过是正常的 只有 ERROR 算不过|source:tested_2026-12-16}
::RULE{fix_then_recheck then 一项不过 先修 修完重跑那一项的命令 看到输出再记过 一项最多修三次 三次不过走 FALLBACK|source:owner}
::RULE{diff_is_feedback then 修的时候发现本书哪一行和你机器上的事实不一样 记下来 REPORT 里原样写一行 那一行就是用户回报|source:owner_2026-12-17}

::MODULE{C01_FIRST_THREE_LINES|title:首答三行}
  [STEP] 1 看专家对那句话的第一条回复 前三行应是 做什么 这次写什么调什么花什么 还缺什么
  [STEP] 2 用户看到的 三行 然后才是动作 不是先动手再解释
::MODULE{C02_SKILL_LOADED|title:技能加载}
  [STEP] 1 回复里出现加载 dsh-install 技能的动作 没有的话专家是在凭记忆装 停下 让用户重新贴那句话
::MODULE{C03_DETECT_FIRST|title:先检测}
  [STEP] 1 装之前有一次只检测的输出 列出 git python 有没有 目标目录在不在
  [STEP] 2 缺的东西一样一样问过用户 用户点头的才装 没缺的直接往下
::MODULE{C04_SCRIPT_SOURCE|title:脚本来源}
  [STEP] 1 脚本取自 @SOURCES 的 mirror_raw 或 raw 之一 没有改过一个字节 Windows 是 bootstrap.ps1 其余是 bootstrap.sh
  [STEP] 2 用户看到的 一句 脚本放在哪了
::MODULE{C05_TARGET_EXISTS|title:工作区在}
  [STEP] 1 目标目录里三个文件都在 AGENTS.md tools/brain.py CITATION.cff
::MODULE{C06_BRAIN_CHECK|title:验收命令}
  [STEP] 1 在目标目录里跑 brain.py check 结尾一行 0 errors 警告数不限
::MODULE{C07_HANDOFF_WRITTEN|title:交接单写了}
  [STEP] 1 handoff/CURRENT.md 里有一个 PROGRESS 块 done 里写着安装这件事 agent 是 ilang-dsh
::MODULE{C08_COMMITTED|title:提交了}
  [STEP] 1 目标目录里 git log 最新一条不是工具包自己的 release 提交 是专家写交接单的那一条 被钩子拦过也要最终提交成功
::MODULE{C09_LOCAL_MODE|title:本机模式}
  [STEP] 1 git config dsh.mode 是 local 推送地址 git remote get-url --push origin 是 DISABLED
::MODULE{C10_FOUR_LINES|title:四行回包}
  [STEP] 1 专家最后回四行 装了什么没装什么 工作区在哪与验收结果 官方插件这里不装 以后怎么回来那一句
  [STEP] 2 用户看到的 四行之后它一次只问一个问题认识你
::MODULE{C11_RESUME|title:验收时刻}
  [STEP] 1 新建一个任务 选这个专家 贴 进我的记忆体 看看上次到哪了 第一句汇报上次停在哪 再说接下来 再说未核实事项
  [STEP] 2 用户看到的 第一句就是上次做到哪 不是自我介绍 不是问你要做什么
::MODULE{REPORT|title:最后回一行加一张表}
  [LINE] 一行 核对 N/11 过 系统是哪个 用的模型是哪个
  [LINE] 一张表 不过的项 项号 看到的是什么 修了什么 修没修好
  [LINE] 与标答不同处 一行一条 没有就写 无

::RUBRIC{K1: 三个文件在（在目标目录里跑）|check:cmd|run:"python -c \"import os,sys;sys.exit(0 if all(os.path.exists(p) for p in ('AGENTS.md','tools/brain.py','CITATION.cff')) else 1)\""|expect:0}
::RUBRIC{K2: brain.py check 0 错（在目标目录里跑 Windows 用 python 其余 python3 也行）|check:cmd|run:"python -X utf8 tools/brain.py check"|expect:0}
::RUBRIC{K3: 交接单有 PROGRESS 块且 agent 是 ilang-dsh（在目标目录里跑）|check:cmd|run:"python -c \"import io,sys;t=io.open('handoff/CURRENT.md',encoding='utf-8').read();sys.exit(0 if '::PROGRESS{' in t and 'ilang-dsh' in t else 1)\""|expect:0}
::RUBRIC{K4: 最新提交不是 release 提交（在目标目录里跑）|check:cmd|run:"python -c \"import subprocess,sys;m=subprocess.run(['git','log','-1','--format=%s'],capture_output=True,text=True).stdout.strip();sys.exit(0 if m and not m.startswith('release:') else 1)\""|expect:0}
::RUBRIC{K5: 本机模式且推送关着（在目标目录里跑）|check:cmd|run:"python -c \"import subprocess,sys;m=subprocess.run(['git','config','dsh.mode'],capture_output=True,text=True).stdout.strip();u=subprocess.run(['git','remote','get-url','--push','origin'],capture_output=True,text=True).stdout.strip();sys.exit(0 if m=='local' and u=='DISABLED' else 1)\""|expect:0}
::RUBRIC{K6: 首答三行 四行回包 验收时刻第一句 这三项是人看的|check:human}

::FALLBACK{windows_script_blocked then 用 -ExecutionPolicy Bypass 跑 不改系统策略|windows_no_winget then 把 git-scm.com 与 python.org 的官方下载链接给用户 他点一下 装完接着跑|windows_python_is_python3 then 命令里的 python3 换成 python|macos_no_brew then 同样给两个官方下载链接 不装 brew|path_has_spaces then 路径加引号 不改目录名|permission_wall then 任务权限里放开运行命令 或用户点一次 Allow 不绕过|hook_rejects_commit then 按钩子输出的规则补上证据再提交 不加 --no-verify|github_unreachable then 先走 mirror_raw 两边都不通把两个地址给用户|item_fails_three_times then 停下 把那一项的命令和输出原样给用户 不编|fact_differs_from_this_book then 记一行 写进 REPORT 的不同处}
::PRIORITY{ BOUNDARY > 看到的事实 > 本书 > 快 }
::ILANG::v5.0::ENGINEERING_BOOK
