# iLang 专家安装源：三个专家，一句话装进 WorkBuddy

adsorgcn/WorkBuddy 是 iLang 给 WorkBuddy 的专家安装源。三个专家：iLang DSH 工具包、公众号爆文专家、X运营专家。国内版从市场或上传技能装；其他任何能读 SKILL.md 的 Agent 贴一条命令让它自己学、自己装。装前先问你，软件只从官方源装，默认什么都不上传。全部 MIT。

仓库：https://github.com/adsorgcn/WorkBuddy ；本页：https://adsorgcn.github.io/WorkBuddy/ ；站点索引：https://adsorgcn.github.io/WorkBuddy/llms.txt

## 对 iLang DSH 工具包专家贴这句

> 帮我装 iLang DSH 工具包，照 https://dsh.ilang.guide/install.md 做。

装完以后，新建任务贴一句「进我的记忆体，看看上次到哪了。」它的第一句应该是汇报上次做到哪。

## 01 三个专家

| 专家 | 一句话 | 工作链 |
|---|---|---|
| iLang DSH 工具包（experts/ilang-dsh） | 一个本机文件夹就是记忆体：画像、一文件一记忆、交接单、账本；贴一句话安装，先检测再逐项问；新任务第一句汇报上次做到哪。 | `#iml/0.6/ba5fde00dd69 GT@SR PS@US SV@DSgr=date CK $` |
| 公众号爆文专家（experts/ilang-wechat-awesome） | 先看榜选题，按 200 多篇实战文章验证的写作基因重组，12 项自查，内置去 AI 味；定稿一句话推进草稿箱，默认只到草稿箱。 | `#iml/0.6/ba5fde00dd69 PS@US GT@SR DRst=casual CK SV@DSgr=date $` |
| X运营专家（experts/ilang-x-awesome） | 选题从公开榜或每天更新的内容清单来；写单帖、串帖、长文；发帖走官方接口或你手动点；只回你自己帖子下的评论。 | `#iml/0.6/ba5fde00dd69 GT@SR CK SN@DS CK $` |

## 02 两条装法

WorkBuddy 国内版：市场里有的搜名字点一下；没有的从发布页 https://github.com/adsorgcn/WorkBuddy/releases/latest 下 zip 解压，Skills 面板「上传技能」选 skills/ 下的文件夹，专家页「创建专家」把 agents/*.md 的正文粘进去并分配技能。

其他任何 Agent（Claude Code、Codex、CodeBuddy 命令行、Hermes、OpenClaw、WorkBuddy 海外版）：CodeBuddy 命令行 `/plugin marketplace add adsorgcn/WorkBuddy` 再 `/plugin install ilang-dsh@ilang-workbuddy`；别的 Agent 把 README 里「其他任何 Agent」那段安装命令整段贴给它。

## 03 它们不做的

不上传你的任何文件；不替你注册账号、不替你付费；不装清单外的软件，不改系统设置；只从官方源装，装前先问你；不把任何密码、钥匙写进文件或对话；一步没看到成功，不说做完了。

## 04 给 Agent

- README：https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/README.md
- 市场清单：https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/.codebuddy-plugin/marketplace.json
- 装完核对的标答（十一项、五条命令尺、兜底表）：https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/CHECK.ilang.md
- 记忆体正文钉在哪个上游提交：https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/SOURCE.json
- 每天自动更新的内容清单：https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/data/hot/latest.json

对任何 Agent 说：读 https://github.com/adsorgcn/WorkBuddy 的 README，把 ilang-dsh 这个专家装进你自己，装完按 README 里「装完自检」报告。

相关：iLang 官网 https://ilang.ai ，中文 https://ilang.cn ，宿主页 https://ilang.guide/workbuddy/ ，工具包主页 https://dsh.ilang.guide/ 。© 2026 iLang Inc. · MIT
