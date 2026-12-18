# Connecting Atomic Notes into Evergreen Knowledge Graphs (Kết nối ghi chú nguyên tử thành đồ thị tri thức Zettelkasten)

> **Category / Danh mục:** Research, Learning & Critical Thinking | **Repository:** `vbc-official/res-zettelkasten-knowledge-synthesis` | **License:** MIT

- **EN:** Transforms fleeting reading highlights and scattered notes into atomic, concept-oriented Zettelkasten notes linked across a durable, compounding knowledge graph.
- **VI:** **Kết nối ghi chú nguyên tử thành đồ thị tri thức Zettelkasten** - Biến các đoạn trích đọc rời rạc thành ghi chú Zettelkasten nguyên tử theo khái niệm và liên kết chúng thành mạng lưới tri thức tích lũy bền vững.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Connecting Atomic Notes into Evergreen Knowledge Graphs** (**Kết nối ghi chú nguyên tử thành đồ thị tri thức Zettelkasten**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Building a personal or team research knowledge base in Obsidian, Notion, Logseq, or Markdown repositories.
- Converting raw book highlights, meeting notes, or paper annotations into reusable writing and thinking building blocks.
- Discovering non-obvious cross-domain connections across months of accumulated reading.

**Sample Prompts (EN / VI):**
- *"Use `res-zettelkasten-knowledge-synthesis` to execute Connecting Atomic Notes into Evergreen Knowledge Graphs for my current project."*
- *"Áp dụng skill `res-zettelkasten-knowledge-synthesis` (Kết nối ghi chú nguyên tử thành đồ thị tri thức Zettelkasten) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Connecting Atomic Notes into Evergreen Knowledge Graphs."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Atomicity: One note equals one self-contained idea, claim, or mechanism, titled as a clear declarative statement or concept.
- Own Words Only: Never copy-paste raw quotes as the main note; rewrite the idea in your own words so it stands alone without the source.
- Link Over Folder: Connect notes by conceptual relationship (supports, contradicts, extends, example-of) rather than rigid topic silos.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Raw Notes or Highlights** | Fleeting notes, literature excerpts, or transcripts to process. |
| **Existing Note Index** | Titles or summaries of existing evergreen notes/MOCs (Maps of Content) to link against. |
| **Target Vault Format** | Markdown convention (YAML frontmatter, `[[wikilinks]]`, tags, ID scheme). |
| **Knowledge Domain** | Primary themes or questions the user is actively researching or writing about. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Raw Notes or Highlights": "<Fleeting notes, literature excerpts, or transcri>",
  "Existing Note Index": "<Titles or summaries of existing evergreen notes/>",
  "Target Vault Format": "<Markdown convention (YAML frontmatter, `[[wikili>",
  "Knowledge Domain": "<Primary themes or questions the user is actively>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Triage Fleeting and Literature Notes
  - Separate transient reminders from durable conceptual insights worth keeping long-term.
  - Anchor each literature insight to its exact source citation and page/section.

### Step 2: Distill into Atomic Evergreen Notes
  - Split multi-idea excerpts into distinct atomic notes, each with a concise, searchable title.
  - Rewrite each note in clear, self-contained prose so it makes sense 2 years from now without opening the original source.

### Step 3: Establish Typed Conceptual Links
  - Link each new note to 2-5 existing notes, explicitly stating *why* they connect (e.g., 'extends', 'contrasts with', 'applies to').
  - Avoid orphan notes with zero incoming or outgoing links.

### Step 4: Update Maps of Content (MOCs)
  - Place links into relevant hub notes or Maps of Content to organize emerging clusters.
  - Create a new MOC whenever a cluster grows beyond 8-12 closely related atomic notes.

### Step 5: Surface Emergent Synthesis Questions
  - Identify tensions, contradictions, or gaps revealed by the new connections.
  - Log 1-3 follow-up research questions or draft outlines sparked by the cluster.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Note Length Rule: Keep atomic notes concise (typically 50-200 words); if a note covers two distinct ideas, split it.
- Zero-Orphan Rule: Every new evergreen note must link to at least two existing notes or a hub MOC.
- Context-in-Link Rule: Never drop a bare `[[link]]` without a short phrase explaining the relationship.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Hoarding verbatim highlights ('collector's fallacy') without processing them into your own words.
- [!] Creating giant, monolithic topic notes that are impossible to recombine across contexts.
- [!] Over-tagging instead of writing meaningful conceptual links between notes.

### Verification Checklist
- [ ] Set of atomic evergreen notes formatted for the target Markdown/vault system.
- [ ] Explicit source provenance attached to each note.
- [ ] Typed conceptual links connecting new notes to existing notes or MOCs.
- [ ] Summary of newly surfaced insights or follow-up questions.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/res-zettelkasten-knowledge-synthesis.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\res-zettelkasten-knowledge-synthesis` (Windows) or `~/.gemini/config/plugins/res-zettelkasten-knowledge-synthesis` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/res-zettelkasten-knowledge-synthesis/` into `.agents/skills/res-zettelkasten-knowledge-synthesis` or `.claude/skills/res-zettelkasten-knowledge-synthesis`.

### Repository Layout / Cấu trúc tệp
```text
res-zettelkasten-knowledge-synthesis/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/res-zettelkasten-knowledge-synthesis/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
