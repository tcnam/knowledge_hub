# Knowledge Hub

A Personal Knowledge Management (PKM) vault and study repository organized around the **PARA Method** (*Projects, Areas, Resources, Archive*). It combines plain Markdown notes, book reviews, reusable templates, technical study tracks, and coding practice in a single Git-backed workspace compatible with **Obsidian** and **VS Code**.

---

## Directory Structure

```text
knowledge_hub/
├── 0.Inbox/                   # Quick capture and daily notes awaiting triage
├── 1.Projects/                # Active, goal-oriented initiatives
│   ├── BigdataClusterAdmin/   # Big data cluster administration
│   ├── BookReview/            # Book summaries & reading notes
│   ├── CFA1Journey/           # CFA Level I study plan & notes
│   ├── IELTS8.0Journey/       # IELTS 8.0 preparation
│   └── KnowledgeHubBuilder/   # Designing and evolving this vault
├── 2.Areas/                   # Ongoing domains of continuous learning
│   ├── CS_IT/
│   │   ├── AIEngineer/        # AI engineering concepts & notes
│   │   ├── DataEngineer/      # Compute, DBs, Modeling, Orchestration, Platforms, Storage, Table Formats, Transform
│   │   ├── Leetcode/          # DSA (Python & Java) and SQL (Pandas) practice
│   │   └── SoftwareEngineer/  # Software engineering fundamentals
│   └── Finance/               # Finance, economics, and investing
├── 3.Resources/               # Reusable guides, templates, and reference libraries
│   ├── Guides/                # How-to guides and reference workflows
│   ├── References/            # Books, slides, and courses (local / cloud-only, gitignored)
│   └── Templates/             # Markdown templates (English & Vietnamese)
├── 4.Archive/                 # Completed projects and inactive materials
└── _meta/
    └── assets/                # Shared images, book covers, and diagrams
```

---

## Core Sections

### `0.Inbox`
Entry point for quick thoughts, daily scratchpads, and unprocessed notes before sorting them into `1.Projects`, `2.Areas`, or `3.Resources`.

### `1.Projects`
Time-bound or outcome-driven initiatives currently in progress:
- **BookReview** — Structured reading notes covering finance, investing, business, and product mindset (e.g., *Xiaomi quyết tiến không lùi*, *Trí tuệ tài chính*, *Thị trường chứng khoán*, *Chiến tranh tiền tệ*, *Spotify và những câu chuyện chưa kể*, *Đồng tiền lên ngôi*).
- **BigdataClusterAdmin** — Notes and work around administering big data clusters.
- **CFA1Journey** — Preparation workspace for CFA Level I.
- **IELTS8.0Journey** — Study materials and progress tracking toward IELTS 8.0.
- **KnowledgeHubBuilder** — Meta-project for building and maintaining this repository.

### `2.Areas`
Long-term subjects maintained continuously:
- **CS_IT / DataEngineer** — Organized by architecture layer:
  - *Compute*: Spark, YARN
  - *Database*: Internals, NoSQL (MongoDB), SQL (Oracle, PostgreSQL, SQL Server)
  - *Metastore*: Hive
  - *Model*: Relational, Dimensional, Data Vault
  - *Orchestration*: Airflow
  - *Platform*: Cloudera, HPE
  - *Storage*: HDFS, Parquet
  - *TableFormat*: Delta Lake, Apache Iceberg
  - *TransformFramework*: dbt, SQLMesh
- **CS_IT / Leetcode** — Problem-solving archive with:
  - `dsa/` — 178 Python and Java solutions grouped by pattern (`array`, `string`, `recursion`, `sorting`, `binary_search`, `hash_table`, `linked_list`, `stack_and_queue`, `graph`, `bfs`, `dfs`, `island_matrix_traversal`, `topological_sort`, `heap`, `interval`, `daily`), tracked alongside [`Exec_List.md`](2.Areas/CS_IT/Leetcode/dsa/Exec_List.md).
  - `sql/` — 15 LeetCode SQL problems solved using Python (`pandas`).
- **CS_IT / AIEngineer & SoftwareEngineer** — Ongoing AI and software engineering notes.
- **Finance** — Core finance and investing knowledge base.

### `3.Resources`
Reusable references and tooling for note creation:
- **Templates**:
  - [`book-review-template.md`](3.Resources/Templates/book-review-template.md) (English)
  - [`book-review-template-vi.md`](3.Resources/Templates/book-review-template-vi.md) (Vietnamese)
- **Guides**: Personal guides and checklists.
- **References**: Heavy learning materials (e-books, university slides, course videos). Intentionally excluded from Git so the repo remains lightweight.

### `4.Archive`
Cold storage for completed projects and notes that are no longer actively updated.

### `_meta/assets`
Central directory for embedded images, diagrams, and book covers referenced by Markdown notes via relative paths.

---

## Workflow & Conventions

1. **Capture** — Jot raw ideas or daily notes in `0.Inbox/`.
2. **Organize** — Move notes into the matching project (`1.Projects/`), domain (`2.Areas/`), or reusable reference folder (`3.Resources/`).
3. **Standardize with Templates** — Copy a template from [`3.Resources/Templates/`](3.Resources/Templates/) when starting structured notes such as book reviews. Book review notes use:
   - A Markdown **Properties** table (`Author`, `Category`, `Status`, `Source`)
   - Collapsible `<details>` blocks for chapter/topic summaries
   - GitHub/Obsidian callouts (e.g., `> [!TIP]`) for key mindset shifts
   - Wiki-links (`[[related-note]]`) for cross-referencing
4. **Store Media Centrally** — Place images and diagrams in `_meta/assets/` rather than scattering binaries across note folders.
5. **Archive Regularly** — Move finished projects from `1.Projects/` to `4.Archive/` to keep active folders focused.

---

## Version Control & Sync

This repository is configured via [`.gitignore`](.gitignore) for a hybrid **Git + Local/Cloud** setup:
- **Tracked in Git**: Markdown notes, templates, LeetCode solutions, and lightweight visual assets in `_meta/assets/`.
- **Ignored by Git**:
  - Heavy reference libraries (`/3.Resources/References/`)
  - Large media & archive files (`*.mp4`, `*.mov`, `*.mkv`, `*.zip`, `*.rar`, `*.7z`, `*.iso`, `*.dmg`)
  - Google Drive sync metadata (`.tmp.driveupload/`, `*.gdoc`, `*.gsheet`, `*.gslides`)
  - Local editor & Obsidian workspace state (`.obsidian/workspace*.json`, `.obsidian/cache`, `.idea/`)
  - Python & Java build artifacts (`__pycache__/`, `*.pyc`, `.venv/`, `*.class`)
  - OS metadata files (`.DS_Store`, `Thumbs.db`)

---

## Getting Started

1. Clone or open this directory in **Obsidian** (as a vault) or **VS Code**.
2. Create quick notes in `0.Inbox/` or start a structured note using a template from `3.Resources/Templates/`.
3. Keep large PDFs, books, and videos inside `3.Resources/References/` (synced separately via cloud storage if needed).
