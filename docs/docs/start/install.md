# 两条装法

WorkBuddy 国内版点一点；其他任何能读 SKILL.md 的 Agent 贴一条命令。界面上的字以你看到的为准，装错了它自己会纠。

## WorkBuddy 国内版

<Steps>
  <Step title="市场里有的，搜名字点一下">
    公众号爆文专家在市场里。搜「公众号爆文专家」，认绿色小机器人头像，标签「公众号 去AI味 推草稿箱」。
  </Step>
  <Step title="市场里没有的，从发布页下 zip">
    iLang DSH 工具包、X运营专家：到 [发布页](https://github.com/adsorgcn/WorkBuddy/releases/latest) 下对应的 `-workbuddy-expert-` zip，解压。
  </Step>
  <Step title="Skills 面板「上传技能」">
    选 `skills/` 下的文件夹，一个一个传。iLang DSH 工具包有两个：`dsh-install`、`mem-forever`。
  </Step>
  <Step title="专家页「创建专家」">
    名字照专家名，把 `agents/*.md` 开头两行 `---` 之间以外的正文粘进去，把技能分配给它。
  </Step>
</Steps>

<Callout type="note" title="从 GitHub 市场装到的是技能">
  在任务里让 WorkBuddy 加 GitHub 市场 `adsorgcn/WorkBuddy` 再装 `ilang-dsh`，它能做到，装到的会出现在 Skills 的 Installed 里，开关默认关；专家人设不会进 My Experts。要专家卡，还是走上面四步。
</Callout>

## CodeBuddy 命令行和其他 Agent

Claude Code、Codex、CodeBuddy 命令行、Hermes、OpenClaw、WorkBuddy 海外版，还有以后出的，都是同一条。

CodeBuddy 命令行直接加市场：

```bash
/plugin marketplace add adsorgcn/WorkBuddy
/plugin install ilang-dsh@ilang-workbuddy
```

别的 Agent，整段贴给它：

```text
读 https://github.com/adsorgcn/WorkBuddy 的 README，把 ilang-dsh 这个专家装进你自己，装完按 README 里「装完自检」报告。
```

它先读仓库学会怎么用，再把技能拷进自己的技能目录、把专家正文放进自己的人设，装完自检报告。它自己装不了的那一步（比如桌面版要在界面上传）会告诉你点哪里。README 里「其他任何 Agent」那段是完整的 iLang 安装命令，带一行 IML 工作链。

## 装完贴这句

```text
帮我装 iLang DSH 工具包，照 https://dsh.ilang.guide/install.md 做。
```

它先说三行（做什么、会写什么调什么花什么、还缺什么），再只检测，缺什么一样一样问，你点头的才装；装完 `brain.py check` 要 0 错。以后新建任务贴「进我的记忆体，看看上次到哪了。」，第一句应该是汇报上次做到哪。