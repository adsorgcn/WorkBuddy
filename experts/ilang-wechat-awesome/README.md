# 公众号爆文专家 · WeChat-Awesome v2.3.80

`[PARS:@USER]=>[GET:@SRC]=>[DRFT|sty=casual]=>[CHEK]=>[SAVE:@DST|grp=date]=>[Ω]`
`#iml/0.6/ba5fde00dd69 PS@US GT@SR DRst=casual CK SV@DSgr=date $`

你投喂素材，它按 200 多篇实战文章验证过的写作基因帮你重组成公众号文章。

## 一句话说清楚

作者 200 多篇实战文章背后的结构规律，提取成写作基因装进一个专家。你投喂素材，它帮你重组结构、出 3 个标题、出 MD 正文、生成封面图提示词、内置去 AI 味，12 项自查全绿才交稿。

（背景数据：这批文章在作者自有账号的分享率 8 到 15%，行业爆款线 3%。仅作方法论出处说明，不构成对你文章效果的承诺。）

## 输入 → 输出

```
你的素材（文章 / 数据 / 笔记 / 本地文件）
         ↓
   公众号爆文专家
         ↓
  1. 3 个标题（各标公式类型）
  2. MD 正文（带日期存成新文件）
  3. 封面图提示词（丢给 AI 出图工具）
  4. 自查报告（12 项全绿才输出）
  5. 一句发布建议
  6. 你说「推草稿箱」：转微信 HTML，传图传封面，推进草稿箱，回读核对；认证号你看完说「发」才由它提交发布
```

## 不是什么

这不是"帮我写一篇爆文"的生成器。你不带素材来，它直接拒绝你，并告诉你素材从哪来。

你得自己找素材、自己定角度、自己补个人经历和语气词。专家只负责结构和规范：不编数字、不编经历、不硬塞口语。

## 2.0 比 1.2 多了什么

| 项 | 1.2 | 2.0 |
|---|---|---|
| 写作基因 | 17 条 | 23 条，加了标题、前 150 字、视觉锚点、独家内容、骨架选择、破圈版 |
| 去 AI 味 | 推荐另装 DeAI 专家 | 内置 deAI 三件套，一个专家搞定 |
| 骨架 | 六段式 | 六段式加八区块复盘式，提纲阶段二选一 |
| 合规 | 7 条红线加 6 个品牌简称 | 脱敏表 14 项、翻墙类零容忍、四类不碰话题、一次真实封禁事故的修法 |
| 算法 | 无 | 完读率档、信号权重、发布节奏、发帖时间 |
| 排版 | 只给 ilang.cn/md | 加转微信 HTML 规则和接口推草稿步骤、踩坑清单 |
| 多平台 | 无 | X、HN、Reddit 速查，一稿多发的起点 |
| 协议 | I-Lang v4.0 头 | iLang v5.0 头加 IML 0.5 工作链 |
| 推草稿箱（2.1 新增） | 无 | 技能 wechat-draft-push：官方接口推进草稿箱并回读，个人主体账号也能用；2.3.24 起也能把稿子出成卡片图推成贴图（图片消息） |
| 人审后接口发布（2.2 新增） | 无 | publish 命令：只在人看过草稿说「发」后、且是微信认证企业号时才调发布接口；没有删草稿命令 |
| 选题对标（2.3 新增） | 无 | 技能 wechat-topic-hunter：用你自己的 wxrank key 看榜、找对标号、算阅读中位和爆款倍率，出选题清单；花积分前先报价。有 Apify 令牌时再加低粉爆文日榜、微信指数、留言；有红狐钥匙时直接接红狐官方 MCP，多平台爆文也能看 |

## 包里有什么

```
ilang-wechat-awesome/
├── .codebuddy-plugin/plugin.json      专家配置（市场与 CLI 用）
├── agents/ilang-wechat-awesome.md     专家正文，可整段粘进「创建专家」
├── skills/wechat-article/             技能，可单独上传到海外版 WorkBuddy
│   ├── SKILL.md
│   └── references/                    基因、去AI味、合规、骨架标题、算法节奏、微信格式与接口、自查、封面、多平台
├── skills/wechat-draft-push/          推草稿箱技能，可单独上传
│   ├── SKILL.md
│   ├── scripts/wechat_draft.py        标准库 Python：check / render / push / verify / publish
│   └── references/                    接口笔记、微信 HTML 规则
├── skills/wechat-topic-hunter/        选题对标技能，可单独上传
│   ├── SKILL.md
│   ├── scripts/wxrank_topics.py       标准库 Python：balance / hot / search / accounts / posts / benchmark / article
│   ├── scripts/apify_wechat.py        标准库 Python：me / viral / search / metrics / accounts / history / detail / comments / index / suggest / run
│   └── references/                    wxrank 接口、选题方法
└── avatars/expert.png
```

## 怎么装

见仓库首页 README 的三条装法。

## 许可

MIT · © 2026 静水流深 / iLang Inc.
