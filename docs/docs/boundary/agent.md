# 给 Agent

人看这个站，Agent 取这些文件。每个专家正文开头就是 iLang 声明块，Agent 看不懂会先去读协议再回来。每一页都有 Markdown 孪生。

| 文件 | 是什么 |
|---|---|
| [README.md](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/README.md) | 安装命令与三个专家的全文说明 |
| [marketplace.json](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/.codebuddy-plugin/marketplace.json) | 市场清单 ilang-workbuddy |
| [CHECK.ilang.md](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/CHECK.ilang.md) | 装完核对的标答：十一项、五条命令尺、兜底表 |
| [SOURCE.json](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/experts/ilang-dsh/SOURCE.json) | 记忆体正文钉在哪个上游提交 |
| [data/hot/latest.json](https://raw.githubusercontent.com/adsorgcn/WorkBuddy/main/data/hot/latest.json) | 每天自动更新的内容清单 |
| [llms.txt](/llms.txt) | 本站索引 |

本站每一页在同路径加 `.md` 就是 Markdown 孪生，页首「复制本页」也能拿到。

对任何 Agent 说：

```text
读 https://github.com/adsorgcn/WorkBuddy 的 README，把 ilang-dsh 这个专家装进你自己，装完按 README 里「装完自检」报告。
```