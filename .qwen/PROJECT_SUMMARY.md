# Project Summary

## Overall Goal
Generate a comprehensive `QWEN.md` context file for a personal study knowledge base repository (CityU graduate coursework, AI-assisted exam prep, paper presentation materials, and a Java learning path).

## Key Knowledge

### Repository Identity
- **Not a code project** — a personal learning material repository / knowledge base.
- Remote: `git@github.com:ZZQ323/CityuTest.git`, branch `main`, local path `D:\Projects\one2oneTutorial`.
- Owner: 庄展铨 / Zhanquan Zhuang, student ID `60209978`, CityU postgraduate.
- No build system, no test suite, no lint/format config, no dependency manifests.
- Only 3 scattered Python scripts (document processing utilities, not deliverables).
- Verification is content-alignment with source materials, not compilation or tests.

### Directory Structure
- `cityU/CS5285_Introduction to Cybersecurity/` — Information Security course (midterm completed): lesson notes (6 topics), problem sets, 11 self-made extended lecture PDFs, past exams, cheat sheets, error logs, `.pass_all_exams/` state machine (21 points, all done).
- `cityU/EE5609_CSNetwkArcht_Proto_Apns/` — Computer Networks course (richest content): official slides in `PowerPoint/`, extracted texts in `pdf_extracted/`, per-lecture notes `L01A..L07C` (19 files) in `CompNw/`, midterm papers, quizzes, knowledge maps, English cheat sheet, `.pass_all_exams/` (65 points, 42 done / 23 pending).
- `cityU/EE8403/` — ML in Signal Processing: 11 lectures from 6 instructors, Kaggle group project (ICLR format report), 2-hour open-book AI final exam, HMM/Viterbi homework workspace (`hw1_export/`), `extract_text.py` script.
- `presetation/EE5609/` — Group14 paper presentation on RFBus / Processor-Sharing IoT (ACM SenSys'24): PPT task doc, individual report, EndNote library, downloaded papers, self-drawn images (original + optimized pairs).
- `javaAgent/` — Bilibili BV-number Java learning roadmap; empty `redis/` and `spring/` placeholder dirs.
- `project/` — Empty directory.
- `.agent/` — **Inherited from another project (PetCare / Android-Assignment)**; its build commands, SDK notes, and project structure do NOT apply here.

### `.pass_all_exams/` State Machine Convention
- Per-course exam prep workspace driven by `state.json`.
- Fields: `course`, `slug`, `exam_date`, `exam_type`, `mode` (compact), `stage` (teach/drill/review), `counts`, `points`, `materials`, `next_action`.
- **Schema differs between courses**: CS5285 uses `P01`–`P21` (zero-padded), string-array materials, mastery/note per point, sessions embedded in state.json. EE5609 uses `P1`–`P65` (no padding), object-array materials with `{id, path, source}`, separate `sessions.jsonl` / `errors.jsonl` / `cards.jsonl`.
- Update rule: **incremental only** (change status, append sessions/errors, refresh counts/updated_at). Never rewrite full point lists or delete historical sessions.

### Content Organization Pipeline
```
Official slides (PDF/PPTX) → Text extraction (*_extracted.txt / *.md) → Lecture notes (split by session)
  → Exam point identification (state.json / exam_points.jsonl) → Mock exams & answers → Cheat sheets / Error books / Glossaries
```

### Writing & Naming Conventions
- Body text in Chinese; technical terms kept in English (e.g., `Stop-and-Wait`, `CSMA/CA`).
- Notes named `L<lecture><A|B|C>_<topic>.md`; course-level summaries use `00_`/`98_`/`99_` numeric prefixes.
- Course directories: `<CODE>_<English Name>` with underscores replacing spaces.
- Heavy use of Markdown tables, emoji markers (🔴 high-freq / 🟡 medium / ✅ success / ⚠️ caution), task checkboxes.
- Timestamps: filenames `YYYYMMDD_HHMM`, body text `YYYY-MM-DD`.
- All data must be traceable to source (paper Table/Section numbers cited).
- Original + optimized versions coexist (both must be preserved).

### Critical Pitfalls Documented
1. **`.agent/` is inherited** — PetCare/Android project docs; never apply its commands or structure here.
2. **6 Chinese-named `.md` files in `CompNw/` have mojibake encoding** — unreadable via `dir`, `glob`, or `chcp 65001`; likely non-UTF-8 bytes from WSL-era creation. ASCII-named siblings work fine. Use wildcards to access; don't batch-rename without user confirmation. Prefer ASCII names for new files in `CompNw/`.
3. **`.gitignore` is empty** — all binaries (PDF, PPTX, PNG, ZIP, EndNote, `.idea/`, `.ipynb_checkpoints/`) are tracked. Think before adding large files; don't add `.gitignore` rules without user consent.
4. **Uncommitted directory reorganization** — 52 unstaged deletions + 3 untracked paths. Files moved from `presentation/` and `CompNw/powerprint/` to `presetation/EE5609/` and `PowerPoint/`. Don't revert; verify with `git status` before committing.
5. **Stale absolute paths in documents** — e.g., `/mnt/d/ProjectStore/CityuTest/...` (old WSL path); repo is now at `D:\Projects\one2oneTutorial`. Verify paths before referencing.
6. **Misspelled directory names are permanent**: `presetation/` (not presentation), `iamge/` (not image). Renaming breaks internal links, `state.json` paths, and git history.
7. **Duplicate slide copies**: `PowerPoint/` has authoritative originals; `pdf_extracted/` has reproducible derivatives.

### Git Conventions
- Commit messages: very short Chinese or numeric placeholders, no body/trailer (e.g., `cc9cfc8 123`, `58acda5 识别 EE8403`).
- One merge commit exists in history.
- Don't push unless explicitly asked. `git add` only task-related paths, never `git add -A` (due to uncommitted reorg).
- `*.onnx` configured for Git LFS (`.gitattributes`), but no `.onnx` files currently exist.

### Executable Scripts
- `cityU/EE8403/extract_text.py` — PDF→txt via `pdftotext` (poppler required in PATH), PPTX→txt via zipfile+ElementTree. Hardcoded absolute Windows paths. Generates `extraction_results.json`.
- `presetation/EE5609/downloads/download_papers.py` / `download_papers_simple.py` — download cited papers, requires internet.
- `cityU/EE8403/hw1_export/viterbi_parser.py` — HMM Viterbi assignment code (coursework artifact, not a repo tool).
- No declared Python dependencies or virtual environments.

### Behavioral Rules for Agents
- Primary task is reading/writing documents, not coding.
- Official slides and submitted homework PDFs are read-only source materials.
- Derivative outputs can be regenerated but check they won't overwrite manually-edited versions first.
- New course materials should follow existing structure/style of the same course.
- Never fabricate data, citations, or conclusions for exam/homework content.
- Respect academic integrity boundaries (e.g., EE8403 allows generative AI but requires full conversation logs).

## Recent Actions
- **[DONE]** Explored full directory tree recursively (cityU, javaAgent, presetation, project).
- **[DONE]** Read and analyzed README.md (minimal: `# CityuTest`), .gitignore (empty), .gitattributes (LFS for .onnx).
- **[DONE]** Identified `.agent/` contents as inherited from PetCare/Android project (confirmed via grep: 32 matches for PetCare/Android/gradlew patterns).
- **[DONE]** Read EE8403 course summary (README_EE8403课程总结.md) — 11 lectures, 6 instructors, Kaggle project, ICLR report, open-book AI final.
- **[DONE]** Read both `.pass_all_exams/state.json` files — identified schema differences between CS5285 (P01-P21, mastery, embedded sessions) and EE5609 (P1-P65, separate jsonl files).
- **[DONE]** Read Java learning roadmap (B站 BV numbers).
- **[DONE]** Read PPT Intro task document — identified stale WSL path, confirmed data traceability requirements.
- **[DONE]** Analyzed git log (short Chinese commits) and git status (52 deletions + 3 untracked = directory reorg in progress).
- **[DONE]** Verified CompNw mojibake filenames persist across `dir`, `glob`, and `chcp 65001` — confirmed encoding issue localized to 6 files.
- **[DONE]** Read `extract_text.py` — identified hardcoded absolute paths, pdftotext + zipfile dependencies.
- **[DONE]** Fixed typo in QWEN.md (`.md` → `.png` for optimized image pair example).
- **[DONE]** Generated complete `QWEN.md` (234 lines) covering all sections above.

## Current Plan
- [DONE] Analyze repository structure and identify project type (non-code knowledge base).
- [DONE] Read key files iteratively (up to ~12 files examined including state.json, README, scripts, task docs).
- [DONE] Identify pitfalls, conventions, and behavioral rules.
- [DONE] Write comprehensive QWEN.md with all discovered context.
- [DONE] Fix minor typo in generated QWEN.md.
- No further tasks pending — the `/init` request to generate QWEN.md is complete.

---

## Summary Metadata
**Update time**: 2026-12-02T12:05:23.608Z
