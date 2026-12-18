<#
.SYNOPSIS
PowerShell runner for standalone skill repository res-zettelkasten-knowledge-synthesis.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/res-zettelkasten-knowledge-synthesis'
)

$ErrorActionPreference = 'Stop'
$SkillId = '465'
$SkillSlug = 'res-zettelkasten-knowledge-synthesis'
$RepoUrl = 'https://github.com/vbc-official/res-zettelkasten-knowledge-synthesis.git'

$RequiredInputs = @(
    @{ Field = 'Raw Notes or Highlights'; Detail = 'Fleeting notes, literature excerpts, or transcripts to process.' },
    @{ Field = 'Existing Note Index'; Detail = 'Titles or summaries of existing evergreen notes/MOCs (Maps of Content) to link against.' },
    @{ Field = 'Target Vault Format'; Detail = 'Markdown convention (YAML frontmatter, `[[wikilinks]]`, tags, ID scheme).' },
    @{ Field = 'Knowledge Domain'; Detail = 'Primary themes or questions the user is actively researching or writing about.' }
)
$Checklist = @(
    'Set of atomic evergreen notes formatted for the target Markdown/vault system.',
    'Explicit source provenance attached to each note.',
    'Typed conceptual links connecting new notes to existing notes or MOCs.',
    'Summary of newly surfaced insights or follow-up questions.'
)

$WorkflowSteps = @(
    @{ Step = 'Triage Fleeting and Literature Notes'; Actions = @('Separate transient reminders from durable conceptual insights worth keeping long-term.', 'Anchor each literature insight to its exact source citation and page/section.') },
    @{ Step = 'Distill into Atomic Evergreen Notes'; Actions = @('Split multi-idea excerpts into distinct atomic notes, each with a concise, searchable title.', 'Rewrite each note in clear, self-contained prose so it makes sense 2 years from now without opening the original source.') },
    @{ Step = 'Establish Typed Conceptual Links'; Actions = @('Link each new note to 2-5 existing notes, explicitly stating *why* they connect (e.g., ''extends'', ''contrasts with'', ''applies to'').', 'Avoid orphan notes with zero incoming or outgoing links.') },
    @{ Step = 'Update Maps of Content (MOCs)'; Actions = @('Place links into relevant hub notes or Maps of Content to organize emerging clusters.', 'Create a new MOC whenever a cluster grows beyond 8-12 closely related atomic notes.') },
    @{ Step = 'Surface Emergent Synthesis Questions'; Actions = @('Identify tensions, contradictions, or gaps revealed by the new connections.', 'Log 1-3 follow-up research questions or draft outlines sparked by the cluster.') }
)
$Rules = @(
    'Note Length Rule: Keep atomic notes concise (typically 50-200 words); if a note covers two distinct ideas, split it.',
    'Zero-Orphan Rule: Every new evergreen note must link to at least two existing notes or a hub MOC.',
    'Context-in-Link Rule: Never drop a bare `[[link]]` without a short phrase explaining the relationship.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Connecting Atomic Notes into Evergreen Knowledge Graphs'
            Category = 'Research, Learning & Critical Thinking'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
