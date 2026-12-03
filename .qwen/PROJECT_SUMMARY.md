# Project Summary

## Overall Goal

为 EE8403 期末考试（网页端 GUI AI 豆包 + Google Colab、开卷约 2 小时、不考数学）在 `cityU/EE8403/final/doubao_guide/` 建成一套「读题 → 查路由表选流程 → 逐块粘贴【贴给豆包】提示词拿 Colab 代码」的考点决策树文件树：覆盖 12 份课件提取文本推测出的全部考点，Oxford Flowers 例题经 00_ 路由端到端走通（深度学习路径复用既有 `final/prepared/` 包，不重写代码），供用户（不会写 ML 代码）考场上配合豆包使用。

## Key Knowledge

- **考试与用户边界**：期末允许生成式 AI 但仅限网页 GUI（豆包可登录、支持文件上传/粘贴）+ Colab；评分明确包含「AI 对话日志真实性」，所有指南文件要求全程同一个豆包对话并导出完整记录；用户只会下载/保存数据、知道 `model.fit` 概念，算法原理与写法全靠指南文件喂豆包。
- **课程考点真实分布（已 grep 核实，行号以 `extracted_texts/` 当前版本为准）**：**KNN 零出现**；决策树/随机森林仅 Week09 痕迹（949 行明示 "not a random forest"，正式内容是 XGBoost/CART 与 `GradientBoostingRegressor`）；SVD 仅 L08（SVDefense，truncated SVD + 奇异值熵自适应阈值 L08:898-917/1034）；正式考点 = 线性/Logistic 回归（L01:81-438）、时间序列统计（L02:41-108 + Week09:23-160，ARIMA/Holt-Winters）、时间序列 ML/DL（Week09:197-540/918-970：LassoCV/SVR/XGBoost/LSTM/TCN/Seq2Seq+Quantile）、HMM/Viterbi（L03:1019-2244，含课程自带 Python 代码 `hmm.viterbi("THTHHHTHTTH")`；用户 hw1 就是 Viterbi，`hw1_export/viterbi_parser.py` 是其资产）、N-gram/Transformer/self-attention（L04-part1 + L02:520-737）、聚类/降维（L04-part2: PCA 预处理、t-SNE/UMAP 可视化、NMF）、CNN 代理模型/天线逆向设计（L06:181-330，lr 分段衰减 0.01→0.001→0.0005、batch=512、R²=0.94）、电池 quantile RL/EBITDA 79.3%（Week10:334）、AIoT 自监督（L07:431-540）。
- **prepared/ 既有包**：10 个文件（中文文件名在本机工具输出中乱码，引用以 `prepared/README.md` 内清单为准），含主提示词、分轮脚本 R0-R8、L1-L3 代码模板（已过 py_compile）、胶水单元格 C1-C12、报错对照、AI 日志模板；「最稳用法 5 步」在 README §2；图像分类路线直接路由进该包。
- **doubao_guide/ 文件树规范**：13 个 ASCII 命名文件（00_route / 01_coverage / 10-18 算法指南 / 70 概念问答 / 99 例题走通）；每个指南文件统一三要素 = 开头一行 `> **用法**` + `## 适用场景` + `## 问题→解决方案流程`（步骤A 读数据 → B 清洗 → C 建模 → D 评估 → E 调优）+ 每步 `> 【贴给豆包】` 自包含提示词块 + 文末「考点速记」；00 含考场时间轴、通用读题块、15 行读题判断表。
- **Must not（Goal 约束）**：不改例题 PDF、prepared/ 现有 10 文件、extracted_texts/ 及原始课件（只读引用）；不 git commit/push；不编造 12 份文本与例题中不存在的算法/库/数据集；正文中文、术语保留英文；不包含规避 AI 日志提交的做法。
- **验证教训（重要）**：本机 read_file 对刚写入的文件返回「Wasted call — unchanged」去重提示而非正文，write_file 结果也不含内容——目标验证器因此驳回过一次完成提案；补救方式 = 用**不同的 offset/limit** 重读文件（如 offset=1）把正文直接粘贴为证据。
- **仓库惯例**：非代码仓库无构建/测试命令；`final/` 下例题 PDF 与提交物只读；新文件用 ASCII 名；git 提交信息为简短中文、不 push（本 Goal 未做任何 git 操作）。

## Recent Actions

- **Goal 起草（/goal-draft）**：核实例题 `in_class_assignment_oxford_flowers.pdf`（细粒度图像分类、≥3 项 DL 技术、macro-F1/混淆矩阵、Method Discussion、AI 日志真实性）；发现 `final/prepared/` 已有整包方案；读 `README_EE8403课程总结.md`（期末=每模块开放题、深入一个或比较两个、交报告+完整 AI 日志）；用户三问全选推荐（新建树+路由进 prepared/、全覆盖+标优先级、现成提示词块）；`propose_goal` 获批。
- **考点调查**：8 组 grep + 定向阅读 12 份提取文本，建立 14 个考点家族图谱并逐条核实行号（含 CpG L03:310-381、EBITDA 79.3% Week10:334 等专项 grep）。
- **建成文件树**：分三批写出 `doubao_guide/` 全部 13 个文件；给 99 补「适用场景」节使其也满足三要素结构。
- **验证**：glob 证明 doubao_guide 13 文件与 prepared 10 文件存在；read 00_route 展示读题判断表及其引用文件；grep 三要素全命中（适用场景 11 文件、问题→解决方案 11 文件、步骤A-E 各 10 文件、【贴给豆包】68 处、**用法** 13 文件）；grep 99 走通链路（L20/23-25/27-35/54-55）。
- **完成提案被驳回一次**：验证器判定 check 2（覆盖表）缺内容证据 → 补救（offset=1 重读 01_coverage.md 粘贴全文 + grep 🔴/🟡 命中 14 行 + grep KNN/「不是 random forest」边界行 + 新鲜 glob 对照）→ 第二次提交 `update_goal(status=complete)`，返回 readyForVerification，**等待独立验证器裁决**。

## Current Plan

1. [DONE] Goal 设定与批准（`doubao_guide/` 决策树，Must not 见上）
2. [DONE] 12 份提取文本考点图谱（grep 逐族核实 + 优先级推测）
3. [DONE] doubao_guide/ 13 文件全部写成（含覆盖表、15 行路由表、10 个算法/流程指南、概念问答、例题走通）
4. [DONE] 四项 Done-when 的结构性验证（glob + read + grep 全部命中）
5. [IN PROGRESS] 完成提案第二次提交（readyForVerification）——等待独立验证器裁决；若再被驳回，按反馈补直接证据后重新提交（约定：无证据绝不宣告完成；20 轮预算为起草者默认）
6. [TODO]（Goal 明确排除在完成条件外，由用户执行）：用户拿 Oxford Flowers 例题在豆包+Colab 实测整套决策树效果，反馈后按需迭代指南文件
7. [TODO]（仅用户要求时）：以简短中文提交信息 commit `doubao_guide/`（不 push）；如需同步任何 md→pdf 或改 `prepared/`，先询问用户

---

## Summary Metadata
**Update time**: 2026-12-03T12:20:11.102Z
