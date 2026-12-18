#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
