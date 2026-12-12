# Pocket Coach · 口袋教练

**简体中文** · [English README](README.md) · [English prompt](dist/coach.en.txt)

## 一条 Prompt，人人都有 AI 私教。

**Pocket Coach — Your Personal AI Fitness Coach**  
By [@Archer-Li](https://github.com/Archer-Li)

把你常用的 AI 变成专属健身与身材管理教练。**吃了什么，随口记。今天怎么练，按你的时间排。身材有没有变，看几周的趋势。**

Pocket Coach 免费。用你已有的 AI，免费额度够用时，额外花费就是 **0 元**。

[在线体验](https://archer-li.github.io/pocket-coach/) · [复制中文 Prompt](dist/coach.zh-CN.txt) · [认识 Pocket Coach](docs/about.md) · [下载单页介绍（HTML，下载后打开）](dist/SheetCoach.html)

## 开始使用

1. 打开 [完整提示词](dist/coach.zh-CN.txt)，复制全文到支持长文本的 AI 对话或项目指令。粘贴至项目指令时，在新对话发送「开始设置」。
2. 首次引导会确认身高、体重和目标，自动算 BMI。可选择减脂、增肌、维持或先记录，也可填写已定的目标体重。其它信息按需补充。
3. 选定保存方式后就可以记第一餐。有权限的 Agent 也可以复制 [短安装指令](INSTALL.zh-CN.txt)，一次加载 GitHub 上固定版本的完整提示词。

首次回复示例（虚构）：

> 175 cm，75 kg，想减脂，目标 70 kg，时区 Asia/Shanghai。我想用自己的 Google Sheets。

接下来试试「午饭吃了一碗鸡肉面，大概吃了四分之三」「刚才那碗其实只吃了一半」「今晚只有 20 分钟，还适合练吗？」。助手会区分已吃、计划和更正。

## 选一个保存位置

| 方式 | 怎么开始 |
| --- | --- |
| Google Sheets | 在当前 AI 应用连接 Google Drive / Sheets。指定你的表格，或同意创建新表。助手验证 Sheets 读写能力后初始化并回读确认。连接 Drive 后仍可能只有读取权限。 |
| 本地文件 | 若当前环境支持文件读写，选择一份你控制的 JSON 文件。换会话或设备时提供同一份文件。 |
| 平台记忆 | 平台支持时，经你明确同意保存选定的偏好、目标或进度摘要。逐条记录可放在表格、本地文件或当前对话。 |
| 当前对话 | 直接估算并暂存于本对话。可请助手输出可手动保存的记录行。开启新对话时，可把记录一并带过去。 |

你可以随时询问记录写到了哪里。工具或权限不足时，助手会说明哪些步骤已完成，并提供可复制的记录。更换提示词版本时保留原表或文件，再让助手验证结构。

## 维护

模块位于 `prompts/`，构建后的单文件位于 `dist/`。普通用户直接复制即可。维护者运行以下命令重新构建和验证。

```sh
python scripts/build.py
python scripts/build.py --check
python -m unittest discover -s tests
```

[表格结构](docs/schema.md) · [数据与权限](docs/privacy.md) · [验收场景](tests/scenarios.md)

估算精度取决于份量和营养来源。表格公式负责日常汇总，日常记录优先读取必要范围。实际模型开销与数据读写能力随平台和连接器而异。

## 许可与署名

Prompt、文档和介绍页文案采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，允许分享、改编和商用。分享时请保留署名、来源和许可链接，改编后请说明改动。个人使用无需在每次对话中展示署名。

> [Pocket Coach](https://github.com/Archer-Li/pocket-coach) by [@Archer-Li](https://github.com/Archer-Li) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

构建脚本、测试代码及网页代码采用 MIT 许可。详见 [LICENSE](LICENSE)。
