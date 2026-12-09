# EE8403 期末例题解析与分步 Prompt 控制指南

> **对象**：`EE8403_oxford_flowers102.ipynb` —— 2026-12-03 例题实测成品（豆包一键生成 → Colab T4 真跑 → 回填真实数字；baseline test acc 27.8% → improved 97.4%）
> **配套**：`doubao_guide/`（考场题型路由）、`prepared/`（预置代码工具包）；**考场执行只看《EE8403_考场操作手册.md》**，本文是「为什么」的理解版
> **回答三件事**：① 例题 notebook 每一段在干什么；② 想让 AI 分步生成、自己逐块审核时 prompt 怎么给；③ 考场 5 道题怎么选。
>
> 最后更新：2026-12-09

---

## 0. 手里三套材料先分清

| 材料 | 是什么 | 角色 |
|---|---|---|
| `EE8403_oxford_flowers102.ipynb` | 豆包一键生成的例题成品，已真跑、数字已回填 | **参考答案**：看题目长什么样、成品长什么样 |
| `prepared/`（9 个文件） | 预置代码 L1–L3 + 胶水格 C1–C12 + 契约提示词 + 分轮脚本 + 验收清单 + 报错对照 | **考场主力**（深度学习图像分类题） |
| `doubao_guide/`（13 个文件） | `00_route.md` 读题判断表 + 每种题型一份可整段粘贴的指南 | **考场第一步**：读题 → 路由到对应指南 |

三套并存的时间线：`prepared/`（12-01，工具包）→ 例题一键实测（12-03，产出这份 ipynb，验证考场流程可行）→ `doubao_guide/`（12-03，把例题流程泛化到全部可能题型）。

---

## 1. 例题 notebook 的主线：一条论证链

30 秒版：**102 类花、每类只有约 64 张训练图 → 从零训练必死 → 用 ImageNet 预训练模型微调 → 用 baseline 实验证明这一点 → 误差分析 + Grad-CAM 解释模型行为。**

```
数据少而杂（每类 ~64 张、分辨率 500~1000px 不等、类别不均衡 ≈7.6×）
   ↓
§4 baseline：从零训练 1.2M 参数小 CNN → test acc 27.8%     ← 对照组
   ↓
§5 improved：EfficientNet-B0 两阶段微调 → test acc 97.4%    ← 实验组
   ↓
27.8% → 97.4% 的差距 = 迁移学习的价值（全文中心论点）
   ↓
§6–8 误差分析 + Grad-CAM：模型对在哪、错在哪
   ↓
§9 讨论 + Appendix（AI 工作流日志）
```

**阅读方法**：每个 section 的 markdown cell 讲 why，code cell 只是落地。只读 markdown 可掌握 80% 思路；代码必读处仅两处：**§1 的 split 处理**、**§5 的两阶段微调**（坑都在这）。

---

## 2. 逐段解析（§0–§9）

### §0 Setup —— 环境声明
装 `timm`（预训练模型库）、`kagglehub`（免鉴权下载 Kaggle 数据集）；固定 seed=42（可复现意识本身就是评分点）；`cudnn.benchmark=True` 为纯提速；选择 GPU。

### §1 数据获取与 split 验证 —— 全文最关键的一节
两个坑（也是 Appendix 里 AI 的最大功劳）：
- **坑 1：该 Kaggle 数据集的 `test/` 是 819 张平铺图片、无类别子文件夹** → 没标签没法评估。`resolve_test_split()` 写成三分支：① test/ 有子文件夹 → 直接用；② 平铺但文件名是 Oxford 原始编号 `image_XXXXX.jpg` → 从论文官网 `imagelabels.mat` 查表恢复标签（**本次实际走这条**，打印 `split provenance` 白纸黑字留证）；③ 兜底 → 放弃官方 test，train+valid 重新分层切 80/10/10。
- **坑 2：`ImageFolder` 按字典序排类**（"1","10","100","102","11",…），不是数字序 → 类名映射一律走 `class_to_idx` 字典，绝不假设 0..101 == 类 1..102。
- 最后 assert 三个 split 文件名两两无交集（防泄漏）。产出：train 6552 / val 818 / test 819。

### §2 EDA —— 为后面所有选择攒证据（评分点"choices justified by EDA"的证据链前半段）
三件事各支撑 §3 的一个决定：① 每类 27~206 张（max/min≈7.6×）→ class weights；② 16 张随机样本图（野外采集、姿态/背景各异）→ 几何+颜色增广；③ 分辨率 500~1000px、长宽比不一 → RandomResizedCrop 而非裸 resize。

### §3 数据管道
- **train** 增广：RandomResizedCrop(224) + 水平翻转 + ColorJitter + ±15° 旋转（每次读取随机变一次 ≈ 等效扩数据）；**eval**：Resize(256)+CenterCrop(224)——评估必须确定、无随机，这是纪律。
- Normalize 用 ImageNet mean/std：预训练模型只认它训练时的输入分布。
- `ImageListDataset`：吃 (path, label) 列表 → 三个 split 一套代码。
- class weights = 平均类频 ÷ 该类频 → 少数类权重大（0.31~2.38）。

### §4 Baseline（对照组）
- 先写**复用设施**（§5 原样复用）：`evaluate()`（no_grad + acc/macro-F1）、`run_training()`（AMP 混合精度=fp16 提速 + GradScaler 防梯度下溢；**按 val macro-F1 保留最优 checkpoint**；逐 epoch 打印）、`plot_history()`。
- SmallCNN：4×[Conv-BN-ReLU×2+MaxPool]+GAP+FC，1.2M 参数，从零 12 ep → test acc **0.2784** / macro-F1 0.2022（"从零学不动"的实证）。
- 纪律：最优 checkpoint 只按 val 选；test 全本只在最后各评估一次（无权重 CE，两模型可比）。

### §5 Improved（实验组，技术核心）
- B0 选型：每类 64 张学不了低级滤波器（§4 已证）；ImageNet 特征对自然图直接可用；4.1M 参数 T4 上分钟级一轮。
- **两阶段微调**：Phase 1（3 ep）冻结全部、只放开新建 102 类头 @lr 1e-3——随机头的初期乱梯度会冲坏预训练特征；Phase 2（10 ep）全解冻、**判别式学习率**：backbone 1e-4（通用特征慢调）、head 1e-3（任务头快学）。
- 正则化组合：label smoothing 0.1（细粒度类视觉重叠，防过自信）+ class weights + dropout 0.2 + AdamW wd 1e-4 + cosine 衰减。
- 结果：val macro-F1 0.980（epoch 7 最佳），test acc **0.9744** / macro-F1 0.9731。

### §6 定量评估与误差分析
- `predict_with_probs()` **一次性**在 test 推理并缓存 (true, pred, conf, path)。
- 混淆矩阵 log1p 上色（102×102 直接线性画会全黑）；最混淆类对（双向合并计数）；worst-10 类 F1。
- 实况：21/819 错（2.6%）、无任何类 F1<0.5、最混淆对也只错 1 张——代码打印实测值供 §7/§9 引用，不写预想结论。

### §7 错例展示
置信度最高的 6 个错例（"最笃定却最错"信息量最大），标题带 true/pred/置信度/该混淆方向出现次数；markdown 给模式化解读（同属不同种、颜色主导、小目标/遮挡）。

### §8 Grad-CAM（可解释性）
原理：对预测类 logit 反传 → 拿最后 conv 特征图梯度（forward hook + `retain_grad()`）→ 逐通道全局平均梯度当权重 → ReLU(加权和) → 上采样叠回原图。2 个高置信正确例 + 2 个错例：正确例热区应落在花上，错例暴露模型在看叶/茎/背景——把"模型学到了什么"从猜测变成证据。

### §9 + Appendix
四段讨论：**Advantages**（每条回扣 EDA 与实测数字）/ **Limitations**（同属物种细节、少数类、224px 裁剪、预算）/ **Generalization**（OOD 光照背景、无拒识机制、domain shift）/ **AI-Agent Reflection**（agent 做对了什么/我验证修了什么/它哪里不行——对应评分表的日志真实性）。Appendix A 是工作流日志摘要表；B 是复现说明；末尾 summary cell 汇总打印全部关键数字。

---

## 3. 分步 Prompt 控制法（AI 生成、人来审核）

### 3.1 六条控制原则（任何 notebook 通用）

1. **先契约后代码**：第一个 prompt 不许 AI 写代码，只让它①复述理解、②列交付物清单、③指出风险点；你核对后回"开始"才动笔。
2. **一轮一两块**：每次只要一个 section，明说 "Do not write code for later sections"。
3. **验收靠 print/assert，不靠感觉**：网页 AI 不能执行代码、你也不必逐行读懂——契约里强制"每个关键 cell 打印可核对数字"，验收就是看输出。
4. **出错只许最小修复**：发 traceback，要求"一句话根因 + 完整替换当前格 + 不改其他格 + 禁止用降配置绕过"。
5. **数字唯一来源**：正文引用的数字必须来自打印输出/RESULTS，禁止编造；缺了写 `[MISSING]`。
6. **纪律写进红线**：test 只评估一次、不硬编码测试标签、eval 不用随机增广、最优 checkpoint 只按 val 选。

### 3.2 分轮骨架（对应例题 §0–§9；AI 从零写整本的路线）

> ⚠️ 此表编号针对「AI 从零写整本」路线；`prepared/02_分轮脚本.md` 的 R0–R8 是另一条路线（代码库已预置、AI 只写胶水格）的逐字脚本，两者勿混。

每轮固定节奏：**发 prompt → 拿代码 → 粘进 Colab 跑 → 对验收点 → 过了再要下一轮**。

| 轮 | 让 AI 产出 | Prompt 要点（可抄） | 验收点 |
|---|---|---|---|
| 0 契约 | 计划（无代码） | "Here is the assignment: <题面>. 1) Classify the task; 2) list ALL deliverables as a checklist; 3) list dataset risks BEFORE coding. Do not write code yet." | 清单对题逐条勾；有没有提前指出数据陷阱 |
| 1 | §0 Setup | "Write only the setup cell: install timm/kagglehub, fix seed 42, select device." | 跑通，device=cuda |
| 2 | §1 数据+验证 | "Download the dataset; decide programmatically whether test/ is labeled or flat — if flat with Oxford-style filenames, recover labels from official imagelabels.mat; map classes via class_to_idx (ImageFolder sorts lexicographically!); add a filename-overlap assert." | split provenance 打印出走了哪条分支；泄漏 assert 通过 |
| 3 | §2 EDA | "Per-class counts + imbalance ratio, 16-sample grid, resolution histograms; end with a markdown cell listing the facts that justify preprocessing." | 图全渲染；markdown 每个数字都能在输出里找到 |
| 4 | §3 管道 | "Train augmentation, deterministic eval transform, ImageNet normalization, class weights from TRAIN only — each choice justified by a specific EDA fact." | train/eval transform 分开；eval 无随机 |
| 5 | §4 设施+baseline | "Reusable utilities first (AMP loop, evaluate() with acc+macro-F1, best checkpoint by val macro-F1), then a ~1M-param CNN from scratch, 12 epochs; state expected accuracy range and why." | 训练循环是通用的（§6 要复用）；test 只最后评一次 |
| 6 | §5 improved | "EfficientNet-B0 two-phase fine-tune: freeze backbone + train head 3 ep @1e-3; then unfreeze with backbone 1e-4 / head 1e-3 for 10 ep; reuse your utilities; produce the baseline-vs-improved table." | 参数组方向对（backbone 慢、head 快）；两边评估方式一致 |
| 7 | §6–7 误差分析 | "Cache test predictions ONCE; log-scale confusion matrix, top confused pairs, worst-10 classes by F1, top-6 most confident errors with true/pred/conf." | 预测只算一次；错例图信息完整 |
| 8 | §8 Grad-CAM | "Implement Grad-CAM from scratch (forward hook on final conv stage, gradient-GAP channel weights, ReLU, upsample). Show 2 correct + 2 failures + one markdown cell with the math." | 正确例热区落在花上 |
| 9 | §9+日志 | "Write Method Discussion (Advantages/Limitations/Generalization/AI-Agent Reflection) citing ONLY numbers actually printed above; Appendix summarizing our real prompt sequence; final summary cell." | **逐个数字对着上方输出核对**——AI 最爱在这一步编"符合直觉"的假数字 |

最后一环是**人**的动作（不是 prompt）：跑通 → 让 AI 把预写数字全部替换成实测值 → 核对叙事与真实对话日志一致 → 保存带输出版 → 导出完整日志。12-03 实测教训：AI 预填的"已验证"叙事不会因为真跑而自动变成事实，必须逐条对齐，否则与日志一对即穿帮。

### 3.3 仓库现成的系统（不用自己发明）

| 文件 | 干什么 |
|---|---|
| `prepared/01_主提示词.md` | **契约层**：R0 级 prompt 成品——角色、环境/数据事实卡、C1–C12 结构表、输出协议（CELL 头标记、禁省略号/TODO、结尾 print OK）、红线、自检清单，结尾"先复述理解，等我说开始" |
| `prepared/02_分轮脚本.md` | **分步层**：预置库路线的 R0–R8 逐字对话脚本，每轮含"你发什么/应输出什么/验收点/报错怎么办/通过后发哪句" |
| `prepared/03_报错修复与审查.md` | **修复层**：静态审查 prompt、traceback 修复 prompt、20 条常见错误对照 |
| `prepared/04/05/06_代码模板` | 预置库本体（L1 核心数据 / L2 模型训练 / L3 评估报告），已过语法校验 |
| `prepared/07_胶水单元格.md` | C1–C12 可直接粘贴版（最稳路线连代码都不用 AI 写） |
| `prepared/08_Notebook蓝图与验收.md` | **审核层**：每格预期输出、逐格验收清单、交付物↔评分点映射、超时降级阶梯、"看起来不对但正常"清单 |
| `prepared/09_AI日志与错误对照.md` | **日志层**：prompt log / verification notes / AI-Agent Reflection 模板 |
| `doubao_guide/00_route.md` | 读题判断表：题面特征 → 任务类型 → 指南文件（考场第一步） |
| `doubao_guide/10–18, 70, 99` | 每种题型一份指南；99 是例题走通示范 |

---

## 4. 看不懂代码也能审：三类信号

1. **纪律类**（查红线）：test 有没有偷跑进训练/调参/早停；eval transform 有没有混入随机增广；`shuffle=True` 只该出现在 train loader；最优 checkpoint 只按 val 选；seed 固定。
2. **自洽类**（查结构）：cell 独立可跑（import 齐）；前后格变量名/签名接得上；打印数字互洽（如错例数 = 819 × 错误率）。
3. **证据类**（查诚实）：markdown 每个断言的数字能在上方某处输出找到出处。

**"看起来不对但正常"清单**（考场防误杀，详见 `prepared/08` §5）：baseline 只有 10–30% 正常（从零训练本该弱）；冻结线性探测阶段就 80%+ 正常（ImageNet 特征本就强）；解冻后头几个 epoch 比冻结期略降正常；split 总数差 1 张是 WARN 不是崩溃；CPU 上自动换 MobileNetV3 是预算降级、正常。

---

## 5. 三条生成路线对比

| 路线 | AI 干什么 | 你干什么 | 控制力/风险 | 现状 |
|---|---|---|---|---|
| A 一键全量生成 | 写整本 | 跑 → 修错 → 回填数字 | 最低 / 最高 | 12-03 实测过，产出例题 ipynb，全程 30–40 分钟 |
| B 分轮生成（预置库+R0–R8） | 只写胶水格 C1–C11 | 逐轮粘贴、验收、修复 | 中 / 中 | `prepared/02_分轮脚本.md` 现成 |
| C 预置库最稳用法 | 只写 C1/C12 两段文字 | 粘贴 L1–L3 + C1–C11、跑、贴 RESULTS | 最高 / 最低 | `prepared/README.md` §2 的 5 步法；`doubao_guide/99` 指定为考场路线 |

---

## 6. 考场情报与 5 题选题策略（2026-12-09）

### 考试形式（依据 `../assignments_and_exams.md`）
- 2 小时**开卷**；允许生成式 AI；须交**最终报告 + 完整 AI 对话日志**（评分明确包含日志真实性）。
- **官方补充（2026-12-09 两封考前邮件）**：AI 仅限豆包或 DeepSeek **网页聊天版**（禁 VPN 类工具、禁 AI harness、禁远程连个人电脑）；提交 = **Colab 链接 + AI 对话的官方分享链接**（不接受复制粘贴的文本；中文对话可以）；评分**不以 raw accuracy 为主**——看 critical thinking、解题过程、有依据的设计选择、trade-offs/limitations 讨论；GPU 非必需。
- 每个教学模块一道开放式问题；**考场共 5 题可选**：选 1 题深入分析，或选 2 题比较分析。
- 各题统一评分标准（common marking rubric），出题教师评阅。

### 老师口径（2026-12-09，用户提供）
> "Colab is sufficient, we cover both statistical machine learning and deep learning in our course."

两层含义：① 算力不用担心——Colab 免费 T4 对 DL 题够用；② 5 题会**横跨统计 ML 与 DL 两个流派**——别只准备一边。

### 选题决策顺序（考场 10 分钟内定）

1. 🟢 **有深度学习图像分类题 → 直接选。** 四个理由：① 唯一 12-03 端到端实测过的题型（全链路 30–40 分钟含生成/真跑/修错/回填）；② `prepared/` 预置包把已知坑全内置（test 无标签→数据源三级回退、OOM→自动降 batch、GPU 无配额→自动降 CPU MobileNetV3、超时→自动降 epoch）；③ 交付物↔评分点有现成映射（`prepared/08` §3）；④ "Colab is sufficient" 就是背书这条路线的算力。考场走 `99_oxford_flowers.md` 的路径，换数据集只改 Config 数据源。
2. 🟡 **没有图像题 → HMM/Markov/Viterbi**（`doubao_guide/13_hmm_markov.md`）：hw1 亲手写过 Viterbi parser + 提交过 notebook——全题型中个人最熟、唯一能脱开 AI 独立读懂代码的（审核能力最强）；秒级执行、无 GPU、无大数据下载，2 小时内时间风险最低。
3. 🟡 **再没有 → 经典表格题**（回归/Logistic/树模型 → `10_regression.md` / `17_tree_ensemble.md`）：sklearn 确定性强、训练秒级；无预置库，走 §3.2 的分轮生成法。
4. 🔴 **避开**：时间序列 ML/DL（LSTM/TCN 训练+调参时间黑洞）、LM/Transformer（文本数据工程量大）、纯概念论述（`70_concept_essay.md`——无代码验证环节，AI 日志"真实性"维度吃亏，且拼领域深度）。
5. ⚠️ **Option 2（两题比较分析）慎选**：两套完整工作流塞进 2 小时很挤，除非两题都是轻执行题型；"一题深入"是实测过的节奏。

### 考前准备优先级
1. 图像路线已实测——把 `99_oxford_flowers.md` + `prepared/README.md` 的 5 步流程心里过一遍（不必重跑；要练就只走分轮脚本 R0–R2 找手感）。
2. 扫一遍 `13_hmm_markov.md`（第二选项）。
3. 考场第一步永远是 `00_route.md` 的「通用读题块」：贴题目让豆包归类 → 查判断表 → 跳对应指南，全程同一个对话（日志要完整）。

---

## 依据

- 例题 notebook `EE8403_oxford_flowers102.ipynb`（本文全部数字来自其真实运行输出）
- `prepared/README.md`、`01_主提示词.md`、`02_分轮脚本.md`、`08_Notebook蓝图与验收.md`（2026-12-01/12-03 既有材料，只读引用）
- `doubao_guide/00_route.md`、`99_oxford_flowers.md`（2026-12-03 既有材料）
- `../assignments_and_exams.md`（考试形式）
- 老师 2026-12-09 口径与"考场 5 题"情报：用户提供
- 老师 2026-12-09 两封考前邮件（平台与评分规则、提交链接要求）：用户提供

---

*最后更新：2026-12-09｜经用户口令落盘*
