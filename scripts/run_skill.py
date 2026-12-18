#!/usr/bin/env python3
"""Python runner and input validator for res-zettelkasten-knowledge-synthesis."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "465",
  "slug": "res-zettelkasten-knowledge-synthesis",
  "title": "Connecting Atomic Notes into Evergreen Knowledge Graphs",
  "description": "Transforms fleeting reading highlights and scattered notes into atomic, concept-oriented Zettelkasten notes linked across a durable, compounding knowledge graph.",
  "category": "Research, Learning & Critical Thinking",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Raw Notes or Highlights",
      "detail": "Fleeting notes, literature excerpts, or transcripts to process."
    },
    {
      "field": "Existing Note Index",
      "detail": "Titles or summaries of existing evergreen notes/MOCs (Maps of Content) to link against."
    },
    {
      "field": "Target Vault Format",
      "detail": "Markdown convention (YAML frontmatter, `[[wikilinks]]`, tags, ID scheme)."
    },
    {
      "field": "Knowledge Domain",
      "detail": "Primary themes or questions the user is actively researching or writing about."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Triage Fleeting and Literature Notes",
      "actions": [
        "Separate transient reminders from durable conceptual insights worth keeping long-term.",
        "Anchor each literature insight to its exact source citation and page/section."
      ]
    },
    {
      "stepTitle": "Distill into Atomic Evergreen Notes",
      "actions": [
        "Split multi-idea excerpts into distinct atomic notes, each with a concise, searchable title.",
        "Rewrite each note in clear, self-contained prose so it makes sense 2 years from now without opening the original source."
      ]
    },
    {
      "stepTitle": "Establish Typed Conceptual Links",
      "actions": [
        "Link each new note to 2-5 existing notes, explicitly stating *why* they connect (e.g., 'extends', 'contrasts with', 'applies to').",
        "Avoid orphan notes with zero incoming or outgoing links."
      ]
    },
    {
      "stepTitle": "Update Maps of Content (MOCs)",
      "actions": [
        "Place links into relevant hub notes or Maps of Content to organize emerging clusters.",
        "Create a new MOC whenever a cluster grows beyond 8-12 closely related atomic notes."
      ]
    },
    {
      "stepTitle": "Surface Emergent Synthesis Questions",
      "actions": [
        "Identify tensions, contradictions, or gaps revealed by the new connections.",
        "Log 1-3 follow-up research questions or draft outlines sparked by the cluster."
      ]
    }
  ],
  "rules": [
    "Note Length Rule: Keep atomic notes concise (typically 50-200 words); if a note covers two distinct ideas, split it.",
    "Zero-Orphan Rule: Every new evergreen note must link to at least two existing notes or a hub MOC.",
    "Context-in-Link Rule: Never drop a bare `[[link]]` without a short phrase explaining the relationship."
  ],
  "pitfalls": [
    "Hoarding verbatim highlights ('collector's fallacy') without processing them into your own words.",
    "Creating giant, monolithic topic notes that are impossible to recombine across contexts.",
    "Over-tagging instead of writing meaningful conceptual links between notes."
  ],
  "checklist": [
    "Set of atomic evergreen notes formatted for the target Markdown/vault system.",
    "Explicit source provenance attached to each note.",
    "Typed conceptual links connecting new notes to existing notes or MOCs.",
    "Summary of newly surfaced insights or follow-up questions."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
