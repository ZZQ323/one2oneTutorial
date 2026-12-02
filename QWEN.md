# QWEN.md — one2oneTutorial（CityuTest）仓库指南

## 仓库概览

这是一个**非代码型个人学习资料仓库**（README 标题为 "CityuTest"），由 git 管理。所有者是香港城市大学（CityU）研究生 Zhanquan Zhuang（学号 60209978）。

仓库的核心用途是：**与 AI Agent 一对一协作，制作和维护课程学习笔记、备考材料（考点清单、复习计划、错题本、模拟卷、速查表），以及完成作业/演示文稿类交付物**。这里没有可构建、可测试的软件工程项目的主体，只有少量一次性的 Python 工具脚本。

内容语言约定：笔记正文为**中文**，专业术语保留**英文**原文（如 Confidentiality、Sliding Window、CRC）。

## 目录结构与内容

```
one2oneTutorial/
├── README.md                  # 仅一行标题 "# CityuTest"
├── QWEN.md                    # 本文件
├── .gitattributes             # *.onnx 走 Git LFS
├── .gitignore                 # 目前为空
├── .agent/                    # ⚠️ 多 Agent 协作手册，来自另一个项目（PetCare Android），仅作方法论参考
│   ├── mainAgent.md           # 主 Agent 工作手册（架构师+协调者定位、任务拆分原则）
│   ├── subAgent.md            # 子 Agent 工作手册
│   ├── RETROSPECTIVE.md       # 迭代复盘报告
│   └── lessons-learned-*.md   # 迭代教训记录
├── cityU/                     # 三门课程的全部资料（按课程代码组织）
│   ├── CS5285_Introduction to Cybersecurity/
│   ├── EE5609_CSNetwkArcht_Proto_Apns/
│   └── EE8403/
└── javaAgent/
    └── 学习路线.md            # Java 学习路线（Bilibili BV 号清单，非本仓库工作产物）
```

### cityU/CS5285_Introduction to Cybersecurity（信息安全导论）

| 内容 | 说明 |
|------|------|
| `复习计划.md` | 整合版复习计划：考试信息、知识体系（威胁→服务→机制框架）、考点进度（如 34/41） |
| `exam_points.jsonl` | 考点清单（JSONL，schema 见下文） |
| `简答题PPT速查表.md/.pdf`、`简答题错题本.md`、`算法框架与Q&A.md/.pdf` | 应考速查与错题材料，md 与 pdf 成对出现 |
| `.pass_all_exams/state.json` | 备考工作流状态文件 |
| `lesson_notes/1..6 主题/` | 按主题编号组织的课件 PDF/PPTX + 习题(ex0X.pdf)与解答(ex0X_sol.pdf) |
| `problem_set_1/`、`problem_set_2/` | 作业：题目 PDF/截图、解答 md、提交 PDF（文件名含学号姓名）、完成指南/最终状态 md |
| `stu-share/` | 按课次编号（01-11）的「课件扩展讲解」PDF（同学分享/自制讲义） |
| `期中考试/` | 历年真题 PDF + `MT2025_题目.md`（真题的 markdown 转录） |

### cityU/EE5609_CSNetwkArcht_Proto_Apns（计算机网络架构与协议）

| 内容 | 说明 |
|------|------|
| `知识地图.md` | 以「一个数据包的旅程」为主线串联全部考点，考点以 (P编号) 交叉引用 |
| `笔记v2.md`、`English_Cheat_Sheet.md` | 主笔记与英文速查表 |
| `.pass_all_exams/` | 最完整的备考状态目录：`state.json`、`cards.jsonl`（记忆卡）、`errors.jsonl`（错题）、`sessions.jsonl`（复习会话记录）、`materials/L1-L7.md`（按讲次整理的材料） |
| `pdf_extracted/` | 每讲课件 PDF + 提取出的文本（`*_extracted.txt` 或 `.md`） |
| `iamge/` | ⚠️ 目录名是拼写错误（应为 image），存放从 PDF 提取的插图 jpeg + `EE5609_L3_meta.json`；md 文件可能引用此路径，重命名前须全局检查 |
| `mid1/`、`mid2/`、`test2/` | 期中真题、自编模拟卷（MockHard-predict）及答案、quiz 记录 |
| `presentation/` | 小组论文演示（RFBus 主题）：PPTX、演讲稿 docx、`papers/` 原文 PDF、EndNote 库、`images/` 自制配图（原图+优化版成对）、DOI 列表、个人报告 `prepare/60209978_ZhuangZhanquan_IndividualReport.md`、`downloads/download_papers.py`（一次性下载脚本） |

### cityU/EE8403（机器学习在信号处理中的应用）

| 内容 | 说明 |
|------|------|
| `README_EE8403课程总结.md`、`course_summary.md` | 完整课程总结（师资、逐讲内容、作业与考试要求） |
| `course_analysis.json`、`assignments_and_exams.md` | 课程结构分析与作业/考试说明 |
| `extract_text.py` | 一次性 PDF/PPTX 文本提取脚本 |
| `course_files_export/` | 各讲课件原件（PDF/PPTX） |
| `extracted_texts/` | 课件提取文本（每讲一个 .txt + `extraction_results.json`） |
| `hw1_export/` | HMM/Viterbi 作业：数据文件（.hmm/.fa/.positions）、`viterbi_parser.py`、提交物 `zhuang-zhanquan-60209978-hw4.ipynb/.html`、`my_output.txt`；含 PyCharm 的 `.idea/` 目录 |

## 关键数据格式：`.pass_all_exams` 备考工作流

每门课可有 `.pass_all_exams/` 目录（CS5285 的考点清单放在课程根目录的 `exam_points.jsonl`），这是「通过所有考试」备考流程的状态存储：

**考点条目 schema**（`exam_points.jsonl` 每行一个 JSON，或 `state.json` 的 `points` 字段）：

```json
{"id":"P1","topic":"考点主题","formula":"公式/结论速记","source":"PPT1/Ex2/L2 等来源",
 "priority":"high|medium|low","type":"calculation|concept","status":"pending|done"}
```

**`state.json` 顶层字段**：`course`、`slug`、`created_at`/`updated_at`、`mode`、`stage`（如 review）、`exam_type`（闭卷/开卷、题型）、`exam_date`、`counts`（points_total/points_done/errors/stubborn/cards/materials 汇总）、`points`（P编号 → 考点对象）。

配套文件：`cards.jsonl`（记忆卡）、`errors.jsonl`（错题记录）、`sessions.jsonl`（复习会话日志）、`materials/L*.md`（分讲材料）。

**维护规则**：更新考点状态、新增错题或完成复习会话时，必须同步更新 `state.json` 的 `counts` 与 `updated_at`，保持汇总与明细一致。

## 使用方式（Agent 在此仓库的典型任务）

1. **备考材料迭代**：更新复习计划/知识地图/速查表；将真题、课件、习题整理为带 (P编号) 交叉引用的考点；出模拟卷并附答案；把做错的题记入错题本（`errors.jsonl` / `简答题错题本.md`）并更新 state。
2. **课件文本化**：用 `extract_text.py` 类脚本或 marker 等工具把 PDF/PPTX 提取到 `extracted_texts/`、`pdf_extracted/`，供后续整理引用；插图提取到 `iamge/`（EE5609）。
3. **作业交付**：在对应 `problem_set_*/`、`hw1_export/`、`presentation/` 目录内完成解答 md → 导出提交 PDF；提交文件命名遵循 **`学号_姓名` 前缀**（如 `60209978_Zhanquan Zhuang.pdf`、`zhuang-zhanquan-60209978-hw4.ipynb`）。
4. **新增课程**：在 `cityU/` 下新建 `课程代码_课程名/` 目录，沿用上述结构（课件、考点、真题、作业分目录；必要时建 `.pass_all_exams/`）。

## 注意事项与约定

- **没有构建/测试命令**。Python 脚本（`extract_text.py`、`viterbi_parser.py`、`download_papers.py` 等）都是一次性工具，按需直接 `python <脚本>` 运行，无依赖清单文件。
- **大量二进制文件**（PDF/PPTX/DOCX/jpeg）是原始课件与提交物，属于用户资产：不要改写、重新生成或"优化"它们；md 与 pdf 成对的文件（如 速查表.md/.pdf）更新 md 后如需同步 pdf，先询问用户。
- **`.agent/` 手册描述的是另一个项目（PetCare Android 作业）的多 Agent 工作流**，其中项目结构、Gradle 命令、高德 SDK 教训均与本仓库无关，只借鉴其方法论（任务拆分、迭代文档、教训记录）。
- `iamge/`（EE5609）是既成事实的拼写错误目录，笔记中可能已有相对路径引用，不要擅自重命名。
- **Git 约定**：提交信息为简短中文短语（如 "识别 EE8403"、"信息安全最后兵器"、"ps2"）；`*.onnx` 使用 Git LFS；`.gitignore` 目前为空，新增敏感文件（token 等）前先补 ignore 条目。
- 会话产生的中间产物（脚本、日志、截图）一律放在本仓库目录树内，禁止写入系统 Temp/C 盘路径。
# QWEN.md

本文件为 Qwen Code 在本仓库工作时的上下文说明。

## 项目性质

**这不是代码项目，而是一个个人学习资料库（知识库）。**

仓库原名 `CityuTest`（远程 `git@github.com:ZZQ323/CityuTest.git`，主分支 `main`），
本地路径 `D:\Projects\one2oneTutorial`。内容是香港城市大学（CityU）研究生的课程资料、
AI 辅助备考产出、论文汇报材料，以及一份 Java 自学路线。

- 没有任何构建系统：无 `package.json` / `requirements.txt` / `pom.xml` / `build.gradle` / `Makefile`。
- 没有测试套件，没有 lint/format 配置。
- 仓库里只有 3 个零散的 Python 脚本（见「可执行脚本」），都是文档处理的工具脚本，不构成交付物。
- 因此**不存在「编译验证」「跑测试」这类验证手段**。产出质量靠内容与源材料对齐来验证。

学习者身份：庄展铨 / Zhanquan Zhuang，学号 `60209978`（提交作业与报告时使用该命名格式，
如 `60209978_ZhuangZhanquan_IndividualReport.md`、`zhuang-zhanquan-60209978-hw4.ipynb`）。

## 目录结构与用途

```
one2oneTutorial/
├── cityU/            # 三门课程的全部资料（仓库主体）
│   ├── CS5285_Introduction to Cybersecurity/
│   ├── EE5609_CSNetwkArcht_Proto_Apns/
│   └── EE8403/
├── presetation/      # 论文汇报材料（注意：目录名拼写就是 presetation，非 presentation）
│   └── EE5609/
├── javaAgent/        # Java 自学路线（B 站视频 BV 号清单）+ 空的 redis/ spring/ 占位目录
├── project/          # 空目录（占位）
├── .agent/           # ⚠️ 从别的项目继承来的 Agent 手册，与本仓库无关（见下文）
├── README.md         # 仅一行 "# CityuTest"
├── QWEN.md           # 本文件
├── .gitattributes    # 仅一条：*.onnx 走 Git LFS
└── .gitignore        # ⚠️ 空文件，什么都没忽略
```

### `cityU/CS5285_Introduction to Cybersecurity/`（信息安全导论，已考完期中）

| 路径 | 内容 |
|------|------|
| `lesson_notes/1..6 <主题> (Tutorial N)/` | 每讲的官方 Slides PDF、Notes PDF、练习 `exNN.pdf` 与 `exNN_sol.pdf`、部分 `.pptx` |
| `problem_set_1/`、`problem_set_2/` | 作业题面 PDF、截图、GPG 练习用 `.txt`/`.asc` 文件、自己写的 `ans.md`/`PS2_Solutions.md`、已提交的 PDF |
| `stu-share/` | 11 份自制「课件扩展讲解」PDF（`01-`…`11-` 编号，按教学顺序） |
| `期中考试/` | 历年真题与解答 PDF、`MT2025_题目.md` |
| `简答题PPT速查表.md` / `.pdf` | 从老师 PPT 提取的标准英文表述速查表（简答题答题模板） |
| `简答题错题本.md` | 简答题错误记录 |
| `算法框架与Q&A.md` / `.pdf` | 密码算法计算框架与问答 |
| `复习计划.md` | 备考计划 |
| `exam_points.jsonl` | 考点清单（JSON Lines） |
| `.pass_all_exams/` | 备考状态机：`state.json`（21 个考点全部 `done`）、`materials/`（空） |

### `cityU/EE5609_CSNetwkArcht_Proto_Apns/`（计算机网络架构、协议与应用，内容最丰富）

| 路径 | 内容 |
|------|------|
| `PowerPoint/` | 官方原始课件 `EE5609_L1..L7.pdf` + 两次期中的题目与解答 PDF。**源材料，勿改** |
| `pdf_extracted/` | 课件的文本提取产物：`*_extracted.txt`（L1/L5/L6/L7）、`EE5609_L2..L4.md`，与对应 PDF 并存 |
| `CompNw/` | 按讲次切分的精讲笔记，ASCII 命名：`L01A_Internet_Layering.md` … `L07C_HTTP2_QUIC_CDN.md`（共 19 篇，A/B/C 为同一讲的分节） |
| `CompNw/` 另有 | 6 个中文命名文件（课程大纲、模拟试卷、中英术语表、考点对比表）——**文件名在工具输出里是乱码，见「已知坑」** |
| `iamge/` | 从 PDF 抽出的插图 `_page_N_Figure_M.jpeg` + `EE5609_L3_meta.json`（目录名拼写就是 `iamge`） |
| `mid1/`、`mid2/` | 期中真题；`mid2/` 还有自制的「模拟难题预测卷」`*MockHard-predict*.md` 与配套 `_answers.md` |
| `test2/` | 小测 `quiz2_20261028_2100.md`、`quiz3_20261029_1600.md`（文件名带生成时间戳） |
| `知识地图.md`、`笔记v2.md`、`English_Cheat_Sheet.md` | 课程级总览笔记、英文术语小抄 |
| `.pass_all_exams/` | 备考状态机：`state.json`（65 个考点，42 done / 23 pending）、`materials/L1-L7.md`（7 份讲义摘要）、`cards.jsonl`、`errors.jsonl`、`sessions.jsonl` |
| `CompNw/.video_agent/plugin_root` | 空目录，某插件运行残留 |

### `cityU/EE8403/`（机器学习在信号处理中的应用）

| 路径 | 内容 |
|------|------|
| `README_EE8403课程总结.md` | **本课程最完整的入口文档**：11 讲的讲师与主题、6 位授课教师分工、Kaggle 课程项目三选一、ICLR 格式报告要求、期末「基于报告的 2 小时开卷 AI 考试」规则与可能主题 |
| `course_summary.md`、`course_analysis.json`、`assignments_and_exams.md` | 课程概览、结构化分析、作业与考试要求 |
| `course_files_export/` | 官方课件原件 `EE8403-L01.pdf` … `EE8403_L11.pdf`（含 `L03`/`L04` 的 `.pptx`、Week 09/10 专题 PDF）。**源材料，勿改** |
| `extracted_texts/` | 上述课件的 `.txt` 提取结果 + `extraction_results.json`（提取成败汇总） |
| `extract_text.py` | 生成 `extracted_texts/` 的脚本 |
| `hw1_export/` | HMM/Viterbi 作业工作区：`hw1.pdf`、`marker_output/hw1/hw1.md`（PDF 转 Markdown）、数据文件 `example.fa`/`*.hmm`/`*.positions`、`test1-3.fa`、`viterbi_parser.py`、`my_output.txt`、提交的 `zhuang-zhanquan-60209978-hw4.ipynb` 与 `.html`、`mission_prepared.md`、`temp/`、`.idea/`（PyCharm 工程）、`.ipynb_checkpoints/` |

### `presetation/EE5609/`（Group14 论文汇报：RFBus / Processor-Sharing IoT）

围绕 ACM SenSys'24 论文 *Processor-Sharing Internet of Things Architecture for Large-scale Deployment* 的小组汇报（本人负责 Intro 部分，5–6 分钟）。

| 路径 | 内容 |
|------|------|
| `PPT_Intro_任务文档.md` | **本次汇报的主任务文档**：7 页 slide 的故事线、每页时长、内容要点、配图要求、数据来源汇总、制作步骤、完成标记（7 页均已勾选完成） |
| `论文总结_Group14_RFBus.md` | 论文总结 |
| `关键论文DOI列表.md` | 引用论文 DOI 清单 |
| `注解_新手讲解.md`、`zzq_demostration.md` | 讲稿/新手向讲解、演示脚本 |
| `60209978_ZhuangZhanquan_IndividualReport.md` | 个人报告 |
| `papers/` | 5 篇引用论文 PDF（Ambient Backscatter、Internet-of-Microchips、ChipNet、LEGO 等） |
| `images/` | 自制配图 PNG，每张通常有 `xxx.png` 与 `xxx优化配图.png` 两个版本 |
| `downloads/` | `download_papers.py`、`download_papers_simple.py`（抓取论文脚本） |
| `rfbus_intro_refs/` | `refs_raw.json` → `refs_validated.json`（参考文献原始/已校验两份） |
| `My EndNote Library.enl` + `.Data/` | EndNote 文献库（含 `PDF/`、`sdb/*.eni`） |
| `Group14_Intro_Presentation.pptx`、`intro_zzq.zip`、`Group14 GGBob-Paper Presentation-1.pdf`、`EE5609_work_req.pdf` | 成品 PPT、打包件、组内他人版本、作业要求 |

### `javaAgent/`

`学习路线.md` 是一份纯 B 站视频 BV 号清单（Java 基础 → JavaWeb+AI → 苍穹外卖 → 若依 → 微服务 → 学成在线 → 黑马头条 → 面试，外加 MySQL/JVM/Redis/MQ 等进阶条目）。
`redis/`、`spring/` 是空目录，尚未开始记笔记。

## `.pass_all_exams/` 约定（重要）

每门课程目录下的 `.pass_all_exams/` 是一个**基于状态文件的备考工作区**（配套某个 `pass_all_exams` skill/插件）。
它记录了考点清单与掌握进度，是「继续上次复习」的唯一依据。

`state.json` 通用字段：`course`、`slug`、`exam_date`、`exam_type`、`mode`（`compact`）、`stage`（`teach`/`drill`/`review`）、
`counts`、`points`、`materials`、`next_action`。

`points` 是 `P1…P65` / `P01…P21` 形式的映射，每项含 `topic`、`formula`、`source`（对应哪一讲）、
`priority`（high/medium/low）、`type`（calculation/concept）、`status`（`done`/`pending`）。

⚠️ **两门课的 schema 并不一致，更新前务必先读该课已有的 `state.json` 并沿用其字段形态：**

| | CS5285 | EE5609 |
|---|---|---|
| 考点编号 | `P01`–`P21`（补零） | `P1`–`P65`（不补零） |
| `materials` | 字符串数组（材料相对路径） | 对象数组 `{id, path, source}`，`path` 指向 `materials/L*.md` |
| 额外字段 | 每个考点带 `mastery`(0–1) 与 `note` | 考点只有 `topic/formula/source/priority/type/status` |
| 会话/错题记录 | 内嵌在 `state.json` 的 `sessions[]`（含 `date/stage/content/points_covered/errors`） | 拆成独立 `sessions.jsonl`、`errors.jsonl`、`cards.jsonl` |

修改规则：**只增量更新**（改 `status`、追加 `sessions`/`errors`、刷新 `counts` 与 `updated_at`），
不要重写整份考点清单，也不要删除历史会话记录。

## 可执行脚本

无统一入口，均为一次性工具脚本，按需手动运行。

```bat
:: EE8403 课件文本提取：PDF 用 pdftotext（需 poppler 在 PATH），PPTX 用 zipfile + ElementTree 解析
:: 结果写入 cityU\EE8403\extracted_texts\，并生成 extraction_results.json
python "D:\Projects\one2oneTutorial\cityU\EE8403\extract_text.py"
```

- `extract_text.py` 的 `TARGET_DIR` / `OUTPUT_DIR` 是**硬编码的绝对路径**，换目录必须先改常量。
- `presetation\EE5609\downloads\download_papers.py`、`download_papers_simple.py`：下载引用论文，需要联网。
- `cityU\EE8403\hw1_export\viterbi_parser.py`：HMM Viterbi 作业代码（课程作业产物，不是仓库工具）。
- 仓库未声明任何 Python 依赖版本或虚拟环境。

## 内容组织惯例

每门课大致遵循同一条流水线，新增材料时请沿用：

```
官方课件原件(PDF/PPTX) → 文本提取(*_extracted.txt / *.md) → 精讲笔记(按讲次拆分)
  → 考点识别(state.json / exam_points.jsonl) → 模拟卷与答案 → 速查表 / 错题本 / 术语表
```

观察到的写作与命名约定：

- **正文一律中文**，专业术语保留英文（如 `Stop-and-Wait`、`CSMA/CA`、`count-to-infinity`）；答题类材料另配英文表述（考试是英文的）。
- 笔记按讲次分节命名：`L<讲号><A|B|C>_<主题>.md`（EE5609 CompNw）；课程级汇总文档用 `00_`/`98_`/`99_` 数字前缀排序。
- 课程目录名：`<课程代码>_<课程英文名>`，空格替换为下划线。
- 文档大量使用 Markdown 表格、`##`/`###` 分级、emoji 标记（🔴 高频卡点 / 🟡 中频 / ✅ 成功 / ⚠️ 注意）、
  任务清单 `- [ ]` / `- [x]`，并在文末标注「最后更新 / 版本 / 作者」。
- 时间戳格式：文件名用 `YYYYMMDD_HHMM`（如 `quiz2_20261028_2100.md`），正文用 `YYYY-MM-DD`。
- **数据必须可溯源**：`PPT_Intro_任务文档.md` 明确要求「所有数据必须来自论文原文，不得伪造」，
  每个数字后面标注来源（论文 Table/Section 编号）。写课程或论文类材料时沿用这一要求，并为每个论点标注 `数据来源`。
- 同一产物常并存「原始版 + 优化版」（如 `images/xxx.png` 与 `images/xxx优化配图.png`、`refs_raw.json` 与 `refs_validated.json`、
  `模拟试卷_EE5609.md` 与 `..._答案.md`），**两版都要保留**。

## 已知坑与注意事项

1. ⚠️ **`.agent/` 目录是从另一个项目继承来的，与本仓库无关。**
   `mainAgent.md`、`subAgent.md`、`RETROSPECTIVE.md`、`lessons-learned-*.md` 描述的是
   **PetCare（Android-Assignment）**项目：`GroupWork/AndriodMVPv2/`、`petcare-backend/`、`./gradlew assembleDebug`、高德地图 SDK 等。
   **这些目录在本仓库根本不存在，其中的构建命令、项目结构、SDK 经验一律不要套用到这里。**
   可借鉴的只有通用方法论（主 Agent 拆分任务、子 Agent 限制在 1–2 个文件、错误立即记录、分批迭代）。

2. ⚠️ **`CompNw/` 下 6 个中文命名的 `.md` 文件名是乱码编码**（`00_EE5609_*.md`、`00_*.md`、
   `98_*.md`、`99_*.md`、`ģ*EE5609*.md` ×2），`dir`、`glob`、改 `chcp 65001` 都无法正确显示，
   推测是早期在 WSL 路径下创建时留下的非 UTF-8 文件名。
   - 同目录的 19 个 ASCII 命名文件（`L01A`…`L07C`）以及**其他目录**的中文名文件（`知识地图.md`、`笔记v2.md`、`简答题PPT速查表.md`）都正常。
   - 需要访问这 6 个文件时用通配符匹配，或先请用户确认后再重命名为 ASCII；**不要自行批量重命名**。
   - 新建文件时，在 `CompNw/` 里优先用 ASCII 文件名。

3. ⚠️ **`.gitignore` 是空文件**，什么都没忽略。结果是 PDF、PPTX、PNG、ZIP、EndNote 库、
   `.idea/`、`.ipynb_checkpoints/`、`temp/` 全部进了版本库，仓库体积大。
   新增大二进制文件前先想清楚是否真要提交；但**不要擅自添加 .gitignore 规则**——那会让已跟踪文件的行为发生变化，需先与用户确认。

4. ⚠️ **工作区有一次尚未提交的目录重组**（截至本文档生成时）：52 个已删除未暂存文件 + 3 个未跟踪路径。
   原本在 `cityU/EE5609_CSNetwkArcht_Proto_Apns/presentation/` 和 `.../CompNw/powerprint/` 的内容，
   已被移动到 `presetation/EE5609/` 和 `cityU/EE5609_CSNetwkArcht_Proto_Apns/PowerPoint/`。
   **这是用户的既有工作，不要还原、不要 `git checkout` 撤销**。提交前先用 `git status` 核对。

5. ⚠️ **文档里存在过期的绝对路径。** 例如 `PPT_Intro_任务文档.md` 仍写着
   `/mnt/d/ProjectStore/CityuTest/cityU/EE5609_CSNetwkArcht_Proto_Apns/presentation/Group14_Intro_Presentation.pptx`
   —— 仓库既换过盘符路径（现在是 `D:\Projects\one2oneTutorial`），该子目录也已改名并移动到 `presetation/EE5609/`。
   引用文档里的路径前先验证其是否仍存在。

6. 目录名拼写错误但已成事实：`presetation/`（应为 presentation）、`iamge/`（应为 image）。
   **保持现状**，改名会破坏文档内链、`state.json` 里的 `materials.path` 和历史提交的可追溯性。

7. `cityU/EE5609.../pdf_extracted/` 里 PDF 与提取出的 `.txt`/`.md` 并存，且同一讲在不同目录下有多份副本
   （`PowerPoint/EE5609_L1.pdf` 与 `pdf_extracted/EE5609_L1.pdf`）。**以 `PowerPoint/` 与 `course_files_export/` 里的官方原件为准**，
   提取产物是可再生的派生物。

8. 部分 `materials/`、`project/`、`javaAgent/redis/`、`javaAgent/spring/` 是空目录（Git 不跟踪空目录，靠本地残留）。
   别把「目录存在」当成「里面有内容」。

## Git 现状与提交风格

- 分支：`main`；远程：`origin git@github.com:ZZQ323/CityuTest.git`（SSH）。历史中出现过一次 merge commit。
- 提交信息风格：**极短的中文或数字占位**，无 body、无 trailer。实际样本：
  `cc9cfc8 123`、`58acda5 识别 EE8403`、`411dd72 信息安全最后兵器`、`e061483 ps2`、
  `c061956 presentation 准备`、`8e969bf 考点识别最新更新，模拟出题习惯`。
- 新提交沿用「一句话中文摘要」即可，说明这次动了哪门课/哪类材料。
- **不要 push，除非用户明确要求**；`git add` 只加本次任务相关的路径，不要用 `git add -A`
  （工作区里混着上文第 4 条那次未提交的重组）。
- `*.onnx` 配置了 Git LFS（`.gitattributes`），但当前仓库里没有 `.onnx` 文件。

## 在本仓库工作时的行为准则

- **主要任务是读写文档，不是写代码。** 典型请求：把课件整理成笔记、识别考点、出模拟卷、
  做速查表/错题本/术语表、写论文汇报稿与 PPT 任务文档、写作业报告、把 PDF 提取成可检索文本。
- **官方课件原件与已提交的作业 PDF 是源材料，只读不改**（`PowerPoint/`、`course_files_export/`、
  `lesson_notes/`、`papers/`、`problem_set_*/` 里的题面与提交件）。
- 派生产物（`extracted_texts/`、`pdf_extracted/`、`marker_output/`、`images/`）可以重新生成，
  但**重新生成前先确认不会覆盖用户手工修订过的版本**（例如 `笔记v2.md` 这类明显是人工迭代过的文件）。
- 新建课程材料时，先读同课程已有的同类文件，沿用它的章节结构、术语和排版风格，不要另起一套。
- 涉及考试/作业内容时，**不得编造数据、引用或结论**；无源可溯的内容要明确标注为推测。
- 涉及学术诚信的边界（例如 EE8403 期末允许用生成式 AI 但**必须提交完整 AI 对话日志**）要如实提示用户，
  不要帮忙规避课程要求。
- 不要动 `.agent/` 里的继承文档（除非用户要求清理），也不要拿它的结论当本仓库的事实。

---

**生成日期**：2026-12-02
**依据**：`README.md`、`.agent/mainAgent.md`、`.agent/RETROSPECTIVE.md`、`cityU/EE8403/README_EE8403课程总结.md`、
`cityU/EE8403/extract_text.py`、两门课的 `.pass_all_exams/state.json`、`presetation/EE5609/PPT_Intro_任务文档.md`、
`javaAgent/学习路线.md`、`.gitattributes`、`git log`、`git status` 及全量目录清单。
