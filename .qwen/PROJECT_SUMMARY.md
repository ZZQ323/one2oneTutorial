# Project Summary

## Overall Goal

为 EE8403（机器学习在信号处理中的应用）期末考试构建并用例题实测一套「读题 → 路由 → 提示词块」的考场决策树文件（doubao_guide/），使用户（几乎无 ML 编码能力）能在豆包 + Google Colab 的考试规则下产出可交付、叙事诚实的 notebook。

## Key Knowledge

- **考试规则**：2h 开卷、仅允许网页 AI（豆包）+ Colab、不考数学推导；**评分明确考察「authenticity of the AI-assisted workflow」与批判性思维，必须提交完整 AI 对话日志**；例题 = `final/in_class_assignment_oxford_flowers.pdf`（要求 ≥3/4 深度学习技术、baseline vs improved、定量评估、Method Discussion 四段、红线：不 hardcode 测试标签/不泄漏/不挑结果）。
- **关键路径**（均在 `D:\Projects\one2oneTutorial\cityU\EE8403\final\`）：
  - `doubao_guide/` 13 个文件（本 Goal 产物）：`00_route.md`（读题判断表 14 行 + 时间轴）、`01_coverage.md`（12 份课件考点覆盖表）、`10-18_*.md` 算法指南、`70_concept_essay.md`、`99_oxford_flowers.md`；统一模板：`> **用法**`、`## 适用场景`、`问题→解决方案流程`、步骤A-E、`【贴给豆包】`块、考点速记、依据行号。
  - `prepared/` 10 个文件：用户既有的 py_compile 验证一键包（主提示词/分轮 R0-R8/代码模板 L1-L3/胶水 C1-C12/AI 日志模板，预算 ≤28 min）。**只读不改**。
  - `EE8403_oxford_flowers102.ipynb`：用户实测交付物（同一路径，跑前旧草稿已被真跑版**覆盖**）。
  - `extracted_texts/` 12 份课件文本（只读，`01_coverage.md` 行号引用基于它）。
- **考点事实**（已 grep 核实，防编造）：KNN 在 12 份文本零出现；决策树/随机森林仅 Week09 痕迹（949 行明示“不是 random forest”）；SVD 唯一正式出处 L08（SVDefense/奇异值平方熵自适应 k）；深度学习唯一成套代码资产是 `prepared/`。
- **Goal 状态**：**已暂停**（runtime 提示：除非用户恢复，不要继续其 objective）。第二次完成提案已提交（补齐了 01_coverage.md 内容证据），验证器裁决未知。用户的豆包实测**不属于** Goal 完成条件。
- **仓库红线**（QWEN.md）：不改官方课件原件与已提交作业；`prepared/`、`extracted_texts/` 只读；git add 只加相关路径、不 push、提交信息为中文短语；`.gitignore` 为空不得擅自加规则。
- **用户偏好**：中文正文 + 英文术语；**执行类指令一次只说一步、给单个可复制块 + 期望输出**（用户反馈过「说这么多我看不懂」）；提交件命名 `60209978` 前缀。
- **检查 AI 生成 notebook 的方法**：只读 python 脚本查 outputs / execution_count / 裸名字行（脚本留在 `.qwen/tmp/inspect_nb_ee8403.py`、`inspect_nb_cell6.py`）。注意：grep 模式 `subdirs\n    subdirs = sorted` 会误命中 `# subdirs` 注释行（本会话已踩过）。
- 豆包聊天记录（thread x0XHuFE5KsFWPeJDV）与 Kaggle 数据集页均无法访问（JS/需登录），一切评价基于文件本体；用户自称用「计划 + GLM5.3」完成，模型名与豆包链接的关系未澄清，以实际提交的日志为准。

## Recent Actions

1. **[DONE]** doubao_guide 13 文件树全部建成；Goal 完成提案曾因「覆盖表内容证据不足」被验证器拒绝一次，补证据（offset 重读 + grep 优先级行 + glob）后重提，随后 Goal 暂停。
2. **[DONE]** 第一轮评价（对象实为用户误传的**跑前旧草稿**）：20 格 code 全部 execution_count=None、0 输出、cell 6 游离 `subdirs` 行（UnboundLocalError 必崩）、§9/Appendix A 预填 "ran top-to-bottom" 与文件事实矛盾 → 给出对策三条 + 存项目记忆 + ask_user_question（被用户取消，因有新信息）。
3. **[DONE]** 用户澄清「上传错了，20min 跑出来了」→ 真跑版复评：19/20 格带输出（第 14 格只定义函数属正常）、执行序号 8→27 连贯（证明第一遍 Run all 崩在 split 格、修复后重跑——用户已实战一次「报错→修复」循环）、13 图、0 报错、`# subdirs` 注释修复确认、源码与输出一致可复现。评价从「不合格/虚构验证」反转为「能交，约 8.5/10，扣分全在叙事层」。
4. **[DONE]** 真实成绩核实：baseline SmallCNN test acc 0.2784 / macro-F1 0.2022（落在预写 25–45% 区间）；improved EfficientNet-B0 **0.9744 / 0.9731**（val 最佳 epoch 7，0.980，无过拟合）；split 6552/818/819（branch 2：官方 `imagelabels.mat` 恢复 test 标签，泄漏断言通过）；类不均衡 27–206/类（7.6×）；错例 21/819（2.6%）、**0 个类 F1<0.5**。
5. **[DONE]** T4 速度答疑：20 min = notebook 自预估的 15–20 min，是免费档 T4（2018 年卡，已开 AMP + cudnn.benchmark）的正常水平；最佳 epoch 是 7，8–10 三个 epoch 白跑约 3 分钟（考场可砍 phase 2 到 7–8 epoch）。
6. **[DONE]** 项目记忆 `project/ee8403-one-shot-notebook-lesson.md` 重写为终版结论（评价对象必须是要提交的那份文件；一键生成→真跑修错→回填对齐的考场可行流程；叙事须与运行/日志逐条一致）。

## Current Plan

1. **[TODO]**（用户执行，已给完整可复制块）把回填提示贴回**原豆包会话**：① §9 把 "(see results table)" 改成真实数字（0.2784/0.2022 vs 0.9744/0.9731）；② 删/改 "Minority classes still lag"（被 0 个类 F1<0.5 证伪）；③ Appendix A 第 3 行改成实际修复（subdirs 行，非编造的 "plotting bug"）、Appendix B wall-clock 改实测 ~20 min；④ 自查 §9「What I verified」逐条——AI 输出后粘回 notebook md 格、重新下载保存（带输出版才是交付物）。
2. **[TODO]** 导出完整豆包 AI 对话日志（作业硬性交付）；提交件命名加 `60209978` 前缀。
3. **[TODO]**（等用户回「加」即动手）把实测验证的流程固化进 doubao_guide：`00_route.md` 时间轴加一行 + `99_oxford_flowers.md` 加「跑通之后：回填数字与日志对齐」一节 + 三条硬规则（交付 ipynb 必须带真实输出；Method Discussion 只准引用真实打印过的数字；AI 预填的「已运行/已验证」一律删除重写）。
4. **[TODO]**（可选）考前 40 分钟限时换数据集（如 Fruits-360）演练：一键生成 → Run all → 修错 → 存带输出版。
5. **[TODO]** 若用户恢复 Goal：先 `get_goal` 看验证器对第二次完成提案的裁决；通过则收尾，被拒则按其指名的证据缺口补。
6. **[TODO]** 决定 `.qwen/tmp/inspect_nb_*.py` 两个检查脚本去留（可留作复检工具）。

---

## Summary Metadata
**Update time**: 2026-12-03T15:30:09.585Z
