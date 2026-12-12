# AGENTS.md — Optimization Theory LLM Wiki Schema

This workspace follows **Andrej Karpathy's LLM Wiki pattern** for **CSE 413 / 5013 Optimization Theory and Applications** (Akdeniz University, Fall 2026–2027, Dr. Taha Yiğit Alkan) and its associated term project (**Exam Room–Date–Time-Slot Optimization**).

## 1. Repository Architecture

```text
opt-theory/
├── docs/                  # IMMUTABLE raw sources (PDFs, notebooks, docx). Never edit or move.
├── wiki/                  # LLM-generated & maintained knowledge pages (concepts, labs, project).
├── index.md               # Master catalog & routing table. Always read this FIRST on any query.
├── log.md                 # Append-only chronological audit trail (ingest / query / lint).
└── AGENTS.md              # This schema & operating manual for AI agents.
```

## 2. Core Operating Workflows

### A. Ingest (Adding New Course Materials)
When new files are added to `docs/` (e.g., Week 07–14 slides, new labs, homework, or papers):
1. Treat `docs/` as **read-only / immutable**. Extract text/metadata without modifying raw files.
2. Create or update the relevant concept, lab, or project pages under `wiki/`.
3. Preserve cross-links between pages (use relative Markdown links so they work in VS Code, GitHub, and Obsidian).
4. Cite exact raw sources (e.g., `docs/27G_CSE413_5013_Optimization_Theory_Week_03.pdf`, Slide 14).
5. Update `index.md` with one-line summaries and metadata for any new or modified pages.
6. Append a dated entry to `log.md` using the strict format:
   ```markdown
   ## [YYYY-MM-DD] ingest | <source filename or batch>
   ```

### B. Query (Answering Questions & Synthesizing)
1. Read `index.md` first to locate the 2–3 relevant pages in `wiki/` instead of re-reading raw PDFs.
2. Follow internal links across `wiki/` pages to synthesize cross-week answers.
3. If a query yields a valuable new synthesis (e.g., a new exam formulation, proof comparison, or experiment design), file it back into `wiki/`, update `index.md`, and append a `query` entry to `log.md`.

### C. Lint (Wiki Health Check)
Periodically (or on user request), audit the wiki:
1. Verify all relative links in `index.md` and `wiki/**/*.md` resolve to existing files.
2. Check for orphan pages (pages in `wiki/` not listed in `index.md`).
3. Detect contradictions, duplicated concept definitions, or stale summaries.
4. Append a `lint` entry to `log.md`.

## 3. Page Conventions
- Start every wiki page with YAML frontmatter (`title`, `category`, `sources`, `updated`, `tags`).
- Keep notation consistent with the course slides (`x`, `f_0(x)`, `∇f`, `∇²f`, `κ`, `c_j - z_j`, `y_i`, `s_i`).
- Include a **Cross-Links** section at the bottom of every page connecting related concepts, labs, and the term project.
- **Academic Integrity Reminder:** Per course policy, any AI assistance used in the term project report or code must be transparently declared in the paper.

## 4. Mandatory Superpowers Workflow (Non-Negotiable)

For **all** engineering, modeling, coding, debugging, and research tasks in this repository (especially the **Exam Room–Date–Time-Slot Optimization** term project), using the installed **`superpowers`** skills is **MANDATORY** — never skip or bypass them:

1. **Session & Skill Gate (`using-superpowers`):** Before responding to any non-trivial request, check whether a `superpowers` skill applies and read its `SKILL.md` first.
2. **Design Before Code (`brainstorming`):** Before creating new features, solver modules, datasets, or experimental scripts, invoke `brainstorming` to align on requirements, constraints, and trade-offs.
3. **Structured Planning (`writing-plans`):** For any multi-step implementation (e.g., MILP model, SA solver, benchmark runner, IEEE paper figures), write an explicit plan using `writing-plans` before touching code.
4. **Execution Discipline (`subagent-driven-development` / `executing-plans` / `dispatching-parallel-agents`):** Execute plans systematically; isolate feature work with `using-git-worktrees` when appropriate.
5. **Test-Driven Development (`test-driven-development`):** Write failing tests first (e.g., hard-constraint feasibility validators, penalty calculation unit tests, LP relaxation bound checks) before implementing solver or generator code.
6. **Root-Cause Debugging (`systematic-debugging`):** On any solver infeasibility, test failure, or unexpected optimality gap, follow `systematic-debugging` before proposing fixes.
7. **Evidence Before Claims (`verification-before-completion`):** Never claim a solver, test suite, or experiment script works without running verification commands and inspecting fresh output.
8. **Review & Integration (`requesting-code-review`, `receiving-code-review`, `finishing-a-development-branch`):** Review major milestones and verify all tests pass before merging or finalizing deliverables.

