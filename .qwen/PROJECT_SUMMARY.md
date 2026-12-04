# Project Summary

## Overall Goal
Install the `pass-all-exams` skill for Qwen Code, then pivot to diagnosing the user's near-zero-score Midterm 1 Question 2 (EE5609 stop-and-wait / sliding-window utilization) by reading their handwritten working via Bailian vision and comparing against the official solutions.

## Key Knowledge

**Repository & project nature**
- `D:\Projects\one2oneTutorial` is a non-code CityU study-materials repo (庄展铨 / Zhanquan Zhuang, student ID 60209978). No build/test/lint commands. Course dirs are now SHORT names: `cityU/CS5285`, `cityU/EE5609`, `cityU/EE8403`, `cityU/EE5415` (QWEN.md long-name paths are stale).
- Shell is **cmd.exe** on Windows. Trap: multiple `%{...}` pairs in one command get eaten by cmd — keep one `%` pair per command. Chinese passes through cmd.exe command lines fine (verified via bl calls).
- Git: branch `main`, remote `git@github.com:ZZQ323/CityuTest.git`. Never push/add/commit unless asked; `.gitignore` is empty.

**pass-all-exams skill (installed this session)**
- Installed at USER level `C:\Users\admin\.qwen\skills\pass-all-exams\` (copied from `D:\Projects\HermesSkills\learn\pass_all_exams-main`, v3.0.0: SKILL.md + 4 references + 2 scripts). NOT in the repo. Verified `python examctl.py --help` runs with local `python` (docs say `python3`).
- `examctl.py` default state root = `Path.home()/.pass-all-exams/courses/<slug>` (HOME dir, does NOT migrate with repo); override with `--root <repo>`. `ingest_materials.py` needs `pip install 'markitdown[all]'` only for PDF/PPTX conversion; pure stdlib otherwise.
- **Convention (saved to USER memory `feedback/pass_all_exams_skill_setup.md`):** skill = global/user-level; `.pass_all_exams` STATE = one per study repo, lives INSIDE the repo so progress migrates with it. Existing repo state: `cityU/CS5285/.pass_all_exams/state.json`, `cityU/EE5609/.pass_all_exams/state.json` (old schema: points map P1–P65, materials as object array, separate sessions/errors/cards JSONL). EE5609 state: 65 points, 42 done / 23 pending (P43–P65), stage=review, mode=compact, errors=10 all corrected, stubborn=0.

**Bailian CLI (`bl`) — critical auth/endpoint facts discovered this session**
- Upgraded `bl` 2.14.0 → **2.18.1** via `bl update`; `bl skill update --all` reported all skills UP_TO_DATE (registry-published skill version stays 2.14.0; CLI/skill versions can differ).
- **Every agent `bl` call must be wrapped with call-attribution env vars** (cmd.exe form): `set "BAILIAN_CALLER_TYPE=agent" && set "BAILIAN_CALLER_NAME=qwen-code" && set "BAILIAN_SKILL_NAME=<owning-skill>" && set "BAILIAN_SKILL_VERSION=2.14.0" && bl ...`. Owning skill: `bailian-protocol` for install/update/config, `bailian-cli` for config/auth, `bailian-gen` for image/video/vision/omni/speech. `--help`/`--version` need no prefix.
- Pre-flight checklist (once/session): read protocol `metadata.version` (2.14.0) → `bl --version` → compare → `npm view bailian-cli version` → if installed older, ASK before upgrading (never silent).
- **Auth gotcha:** env var `DASHSCOPE_API_KEY` overrides config-file key. qwen-code-spawned child processes inherit the STALE process.env value (a registry/setx update does NOT reach already-running qwen-code). To use a freshly-updated key without restarting qwen-code, read it from the registry in the same cmd chain: `for /f "tokens=2,*" %A in ('reg query HKCU\Environment /v DASHSCOPE_API_KEY 2^>nul ^| findstr /i "DASHSCOPE_API_KEY"') do @set "DASHSCOPE_API_KEY=%B" & ...` (value never echoed; bl prints only masked suffix). The fresh env key == config key `sk-s...ju2E` (token-plan).
- **Endpoint gotcha (root cause of an earlier hang):** the token-plan API requires base URL `https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1`. The user's `bl config` base_url is stored WITHOUT the `/compatible-mode/v1` suffix → requests using config endpoint HUNG (timed out at 180s after successful auth). Fix: pass `--base-url "https://token-plan.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"` per call, OR fix config via `bl config set --key base_url --value ...` (offered to user, not yet applied). `bl vision describe` supports `--base-url`, `--api-key`, `--model` (default qwen3-vl-plus), `--prompt` flags.
- Consent rule: when user didn't name Bailian, ask once before first chargeable call (done via ask_user_question; approved). Local files accepted directly (CLI uploads to DashScope temp OSS).

**EE5609 Midterm 1 — Question 2 (the active teaching content)**
- File: `cityU/EE5609/mid1/EE5609_Midterm_1_Questions & Solutions.pdf` (pages 1–5 questions, 6–10 solutions). User calls it "quiz1".
- Q2 setup: full-duplex 8 Mbps link, one-way prop 1.5 ms, frame 1000 bytes total (900 payload), ACK negligible, sender always has data.
- Official Q2(a): T_frame=1 ms, T_cycle=1+2(1.5)=4 ms, U=1/4=0.25, **G = 900×8/(4 ms) = 1.8 Mbps** (G = application-payload throughput, defined as delivered payload bits / total elapsed time).
- Official Q2(b): U(W)=min(1,W/4), G(W)=7.2×min(1,W/4); G≥6 → W≥3.33 → **W=4** (= 2a+1 boundary, a=T_prop/T_frame=1.5).
- Q2(c) Go-Back-N vs Selective Repeat (window 4, frame 4 lost) — not yet discussed.

## Recent Actions
- [DONE] Installed pass-all-exams skill at user level; verified files + `examctl.py --help`.
- [DONE] Clarified with user that skill stays global while `.pass_all_exams` state is per-repo (in-repo); saved convention to USER memory + MEMORY.md pointer.
- [DONE] Abandoned the EE5609 review-progress loop per user ("不做那个复习进度了…现在都要期末了"); read EE5609 state.json/errors.jsonl/sessions.jsonl and L5-Routing.md material (no state edits made).
- [DONE] Read Midterm 1 PDF questions (p1–5) and solutions (p6–10).
- [DONE] Loaded bailian-gen + bailian-protocol skills; ran version pre-flight; upgraded bl 2.14.0→2.18.1; refreshed skills.
- [DONE] Resolved bl auth failures: identified stale env key overriding config; diagnosed the `/compatible-mode/v1` endpoint hang; successfully transcribed the user's handwritten Q2 working via `bl vision describe` (fresh registry key + explicit --base-url).
- [DONE] Diagnosed both of the user's Q2 errors against the official solution and explained them (see Current Plan).

## Current Plan
1. [DONE] Transcribe user's handwritten Q2 work — confirmed two errors:
   - **(a)** throughput denominator used `T_frame + T_prop = 2.5 ms` (one-way frame arrival) instead of the stop-and-wait cycle `T_frame + 2·T_prop = 4 ms` → got 2.88 Mbps instead of correct 1.8 Mbps. Answered their conceptual question: G ≠ "one-sided app-data rate" (that's 7.2 Mbps burst rate); G = delivered payload per wall-clock cycle.
   - **(b)** set `U = 6/8` (used link rate 8 Mbps as basis) instead of payload basis `6/7.2` → got W=3 instead of correct W=4 (W=3 gives G=5.4<6). Their formula `U=W/(1+2a)` was itself correct.
2. [DONE] Delivered two防再犯 mnemonics: (1) for throughput, draw the sender timeline (send+out+back = cycle, denominator is always the cycle); (2) for "payload throughput ≥ X", convert to U target = X/7.2 not X/8.
3. [IN PROGRESS / awaiting user] Offered to fix `bl config` base_url to include `/compatible-mode/v1` so future `bl` calls don't need manual `--base-url` — waiting for user's yes/no.
4. [TODO, optional] Q2(c) Go-Back-N vs Selective Repeat not yet covered — address only if the user asks.
5. [TODO, optional] Whether to log these two Q2 errors into `cityU/EE5609/.pass_all_exams/errors.jsonl` — user said to stop the review-progress loop, so do NOT touch state files unless they ask.

Note: the paused Goal (`de3ec482…`, cheatsheet policies in `cityU/sem-A.md`) remains paused — do not resume unless the user does. This Q2 work is ordinary conversation, no Goal constraints.

---

## Summary Metadata
**Update time**: 2026-12-04T10:00:30.540Z
