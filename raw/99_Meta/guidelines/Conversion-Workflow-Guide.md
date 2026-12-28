# Conversion Workflow Guide

**Purpose**: Convert selected source notes into focused notes in the existing Vault structure.

> Do not create a root-level `wiki/`. The source note remains unchanged; derived notes belong in the existing PARA or `raw/30_WIKI/` folders.

---

## Recommended Workflow (Per Batch)

### Step 1: Choose a Batch

- Pick 5–15 related notes from one folder.
- Avoid mixing unrelated topics.

### Step 2: Check Tracker

Verify none of the files are already marked `done` in `raw/99_Meta/tracking/Conversion-Tracker.md`.

### Step 3: Prepare Conversion Prompt

Use the following template:

```markdown
Follow the current rules in `raw/99_Meta/skills/wiki-conversion.skill.md`.

Task: Convert the following source note(s) into the existing Vault structure.

Raw file(s):
{{list of raw paths}}

Instructions:
1. For each file, determine the best `type`.
2. Create a focused note in the appropriate existing folder; use frontmatter when useful.
3. Add meaningful wikilinks where they improve retrieval.
4. Keep the original source available; create a summary only when it serves a distinct purpose.
5. Update `raw/99_Meta/tracking/Conversion-Tracker.md` when the source is tracked and update a relevant existing MOC when appropriate.
6. Report the exact source and destination paths.

Raw content:
{{paste content of 1-3 files at a time}}
```

### Step 4: Review & Apply

- Review LLM output.
- Save generated Markdown to the correct existing folder under `raw/`.
- Update the relevant MOC if needed.

### Step 5: Update Tracker

Add processed files to `Conversion-Tracker.md` with status `done`.

---

## Tips for Manual Conversion

- **Limit per message**: Paste 1–3 raw notes at a time.
- **Use source summaries**: For long notes, first create a `sources/` page.
- **Track progress**: Update the tracker **immediately** after each batch.
- **Link aggressively**: Connect new pages to existing ones.
- **Keep the source intact**: Do not rewrite or move the source as part of conversion.

---

*This guide focuses on operational workflow. For batch planning, see `Full-Batch-Conversion-Plan.md`.*
