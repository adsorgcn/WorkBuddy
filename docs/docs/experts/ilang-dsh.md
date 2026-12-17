# iLang DSH 工具包

记忆体专家。一个本机文件夹就是记忆体：画像、一文件一记忆、一张写着「做到哪了」的交接单、一本写着每扇门的账本。新任务第一句汇报上次做到哪。

iLang DSH 工具包本来是给 DeepSeek Harness 用的一键包。这个专家把同一套东西装进 WorkBuddy，装在同一个文件夹里，由专家来读和写。

## 怎么用

<Steps>
  <Step title="装">
    对专家贴 `帮我装 iLang DSH 工具包，照 https://dsh.ilang.guide/install.md 做。` 它先说三行，再只检测，缺什么一样一样问，你点头的才装，都从官方源；装完 `brain.py check` 要 0 错。
  </Step>
  <Step title="回来">
    新建任务，选这个专家，贴 `进我的记忆体，看看上次到哪了。` 它的第一句应该是汇报上次做到哪。
  </Step>
  <Step title="核对">
    贴 `照 https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/CHECK.ilang.md 核对，回一行加一张表。` 见 [标答核对](/docs/start/check)。
  </Step>
</Steps>

## 两个技能

- `dsh-install`：安装书，从 [dsh.ilang.guide/install.md](https://dsh.ilang.guide/install.md) 的 DSH-INSTALL 1.2 改给 WorkBuddy，只动三处：第一步看手里有没有跑命令的工具，第五步不装 DeepSeek Harness 的插件，第六步告诉你怎么回来。
- `mem-forever`：记忆体本体。正文逐字镜像自 [adsorgcn/DeepSeekHarness](https://github.com/adsorgcn/DeepSeekHarness) 的 `skills/mem-forever/SKILL.md`，钉在 [SOURCE.json](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/SOURCE.json)，`scripts/sync_dsh.py` 跟上游。

## 工作链

```text
#iml/0.6/ba5fde00dd69 GT@SR PS@US SV@DSgr=date CK $
```

展开成 iLang 是 `[GET:@SRC]=>[PARS:@USER]=>[SAVE:@DST|grp=date]=>[CHEK]=>[Ω]`：先读交接单和记忆，再听你这次要做什么，做完按日期存回记忆和交接单，校验，交付。

## WorkBuddy 里的三个事实

- 任务默认不在工作区里开，专家自己切进去（Windows 默认 `%USERPROFILE%\dsh-memory`，macOS 和 Linux 默认 `~/dsh-memory`）。
- 这里没有 DeepSeek Harness 的插件系统。货架上的官方插件在 WorkBuddy 里不装，对应的能力用技能。
- 记忆默认只在本机这个文件夹里。想换电脑再说「把我的记忆体备份到我自己的私有仓库」。

## 链接

- [源码](https://github.com/adsorgcn/WorkBuddy/tree/main/experts/ilang-dsh) · [zip](https://github.com/adsorgcn/WorkBuddy/releases/latest) · [宿主页 ilang.guide/workbuddy](https://ilang.guide/workbuddy/) · [工具包主页 dsh.ilang.guide](https://dsh.ilang.guide/)