

轮: R0
让 AI 产出: 计划（无代码）
Prompt 要点: "Here is the assignment: <贴题>. Classify the task; list ALL deliverables as a checklist; list dataset risks BEFORE coding. Do not write code yet."
你的验收点: 清单对题逐条勾；有没有提前指出数据陷阱
────────────────────────────────────────
轮: R1
让 AI 产出: §0 Setup
Prompt 要点: "Write only the setup cell: install timm/kagglehub, fix seed 42, select device."
你的验收点: 跑通，device=cuda
────────────────────────────────────────
轮: R2
让 AI 产出: §1 数据+验证
Prompt 要点: "Download the dataset; decide programmatically whether test/ is labeled (subfolders) or flat — if flat with Oxford filenames, recover labels from official imagelabels.mat. Map classes via class_to_idx (ImageFolder sorts lexicographically!). Add a filename-overlap assert."
你的验收点: split provenance 打印出走了哪条分支；泄漏 assert 通过
────────────────────────────────────────
轮: R3
让 AI 产出: §2 EDA
Prompt 要点: "Per-class counts + imbalance ratio, 16-sample grid, resolution histograms; end with a markdown cell listing the facts that will justify preprocessing."
你的验收点: 图全渲染；markdown 每个数字都能在输出里找到