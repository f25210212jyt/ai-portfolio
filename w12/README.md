# W12 阶段项目二：HSK3 作文批改智能体

## 1. 提交物
- [x] 可演示智能体：`system_prompt.md` + `knowledge_base_hsk3.md`
- [x] 演示样例：`demo_case.md`
- [x] 300 字选型反思：`选型反思_300字.md`
- [x] 情绪标签定稿：`情绪标签映射.md`
- [x] 三类情绪截图：`screenshots/emotion_鼓励.png`、`emotion_讲解.png`、`emotion_纠错.png`
- [x] W13 预习记录：`W13预习记录.md`
- [ ] 加分选做：`开源贡献记录.md`（未做则保留说明）

## 2. 平台与演示链接
- 平台：Dify
- 应用名称：HSK3 作文批改智能体
- 演示链接：____（发布后填这里）
- 系统提示词：粘贴 `system_prompt.md`
- 知识库：上传 `knowledge_base_hsk3.md`，等待索引完成

## 3. 复现步骤
1. 新建作文批改应用，系统提示词完整粘贴 `system_prompt.md`。
2. 上传 `knowledge_base_hsk3.md` 作为知识库，确认索引完成。
3. 粘贴 `demo_case.md` 中的“学生作文”测试，确认输出：
   - 优点 / 问题 / 修改建议三段；
   - 每段至少一个“例句：……”；
   - 涉分结论含【需教师复核】；
   - 最后一行是“情绪：鼓励/讲解/纠错”之一。
4. 按 `情绪标签映射.md` 的三类测试输入各跑一次，截图放入 `screenshots/`。
5. 发布分享链接，填入本文件第 2 节。

## 4. 离场验收单
- [x] 贴作文→三段式反馈+每段例句
- [x] 【需教师复核】出现在涉分结论处
- [x] 情绪标签出现在输出末尾，三类各一张截图
- [x] 选型反思草稿：三维度分数+“我选 Dify”结论句
- [x] `git status` 无 `.env`；截图与文档已准备 push

## 5. 安全声明
- 本提交只用自编、脱敏语料，不含真实学生姓名、学号、校名。
- 不含任何真实 API key、`.env`、录屏密钥。
- 知识库与提示词已留通用文本格式，平台停服可迁移。

## 6. 提交命令
```bash
git add README.md system_prompt.md knowledge_base_hsk3.md demo_case.md 选型反思_300字.md 情绪标签映射.md W13预习记录.md 开源贡献记录.md screenshots/*.png
git status   # 确认无 .env、无密钥
git commit -m "W12阶段项目二：HSK3作文批改智能体+选型反思+情绪标签"
git push