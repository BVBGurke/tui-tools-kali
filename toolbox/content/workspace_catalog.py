"""
Workspace category catalog.

Each category entry feeds both the workspace browser and the dashboard. The
goal is to make the interface feel opinionated and helpful even before the
user drops in any real files.
"""

from __future__ import annotations

WORKSPACE_CATEGORY_CATALOG = {
    "exploits": {
        "label": "Exploits",
        "description": "Research, draft exploits, and proof-of-concept variations.",
        "icon": "EX",
        "empty_message": "No exploit material yet. Use drafts for unfinished ideas and research for references.",
        "subfolders": {
            "linux": "Local or remote Linux-focused exploit material.",
            "windows": "Windows-specific exploit notes, chains, and drafts.",
            "web": "Web application exploit material and reproducible cases.",
            "local": "Privilege escalation or local execution paths.",
            "research": "Reference notes, advisories, and rough writeups.",
            "drafts": "Half-finished exploit concepts waiting to be cleaned up.",
        },
        "workflow_notes": [
            "Keep raw notes in research before turning them into cleaner drafts.",
            "Treat every exploit directory like a small case file with context and reproduction notes.",
            "Store supporting screenshots or transcripts next to the relevant draft when useful.",
        ],
        "section_cards": [
            {
                "title": "What belongs here",
                "body": "Use this category for exploit knowledge that still needs structure. The folder layout separates target families so the workspace stays readable as it grows.",
            },
            {
                "title": "Recommended habit",
                "body": "Pair every draft with a short note explaining the trigger, expected outcome, and what still needs confirmation.",
            },
        ],
    },
    "payloads": {
        "label": "Payloads",
        "description": "Reusable payload ideas, templates, and delivery variations.",
        "icon": "PY",
        "empty_message": "Payload folders are ready. Start with templates so later variants stay organized.",
        "subfolders": {
            "shells": "Shell payloads, transport wrappers, and transport experiments.",
            "web": "Web-delivered payload concepts, loaders, or response handlers.",
            "staged": "Multi-step or staged payload material.",
            "custom": "Project-specific payloads that do not fit the default groups.",
            "templates": "Base payload patterns you plan to reuse or adapt.",
        },
        "workflow_notes": [
            "Templates prevent duplication when the same payload structure is reused in multiple places.",
            "Keep staged payload notes near the chain description so dependencies stay visible.",
            "Use custom only for truly project-specific material; otherwise prefer one of the named groups.",
        ],
        "section_cards": [
            {
                "title": "Why templates matter",
                "body": "As payload variants multiply, templates become the fastest way to keep naming and structure consistent.",
            },
            {
                "title": "Good default",
                "body": "If you do not yet know where something belongs, put it in templates first and move it later.",
            },
        ],
    },
    "scans": {
        "label": "Scans",
        "description": "Discovery results, exports, notes, and repeatable scan records.",
        "icon": "SC",
        "empty_message": "No scan history yet. Quick and full folders are ready for first-pass and deeper runs.",
        "subfolders": {
            "quick": "Fast discovery passes or rough first-contact results.",
            "full": "Longer, more complete scan output or detailed enumerations.",
            "notes": "Interpretation notes that explain what the raw output means.",
            "history": "Archived snapshots from previous runs or previous targets.",
            "exports": "CSV, JSON, or other machine-readable scan exports.",
        },
        "workflow_notes": [
            "Separate raw scan results from human notes so both stay readable.",
            "History is ideal for snapshots you want to retain but not keep in the primary view.",
            "Exports are helpful when you later automate parsing or reporting.",
        ],
        "section_cards": [
            {
                "title": "Suggested rhythm",
                "body": "Start with quick, promote meaningful results into notes, and archive older passes into history when the target evolves.",
            },
            {
                "title": "Keep it clean",
                "body": "If a scan produces multiple output formats, keep them together in exports and summarize the key signal in notes.",
            },
        ],
    },
    "wordlists": {
        "label": "Wordlists",
        "description": "Reusable username and password collections plus merged custom lists.",
        "icon": "WL",
        "empty_message": "No wordlists yet. The structure already separates source lists from merged lists.",
        "subfolders": {
            "users": "Username candidates or enumeration results.",
            "passwords": "Password candidates, defaults, and source lists.",
            "custom": "Hand-tuned or project-specific list variations.",
            "merged": "Combined, deduplicated lists meant for repeat use.",
        },
        "workflow_notes": [
            "Merged is a good place for final reusable outputs rather than raw inputs.",
            "Keep custom lists small and targeted so they remain useful later.",
            "Separate usernames from passwords to make later combinations easier.",
        ],
        "section_cards": [
            {
                "title": "Practical organization",
                "body": "This layout makes it easy to keep harvested candidates apart from curated lists you actually want to reuse.",
            },
            {
                "title": "Nice habit",
                "body": "Store a short note next to merged lists describing where the source material came from.",
            },
        ],
    },
    "loot": {
        "label": "Loot",
        "description": "Collected credentials, files, hashes, and reporting artifacts.",
        "icon": "LT",
        "empty_message": "No loot captured yet. Reports gives you a place for sanitized summaries from the start.",
        "subfolders": {
            "creds": "Collected credential material or credential notes.",
            "hashes": "Hash collections or hash cracking notes.",
            "files": "Interesting files copied or referenced from a target.",
            "reports": "Human-friendly summaries of important findings.",
        },
        "workflow_notes": [
            "Reports can stay readable even if creds and hashes get noisy.",
            "Use files for noteworthy artifacts, not every raw copy you produce during testing.",
            "Keep loot entries annotated so you remember where they originated.",
        ],
        "section_cards": [
            {
                "title": "Human-readable summary",
                "body": "A short report file is often more valuable than a large pile of raw artifacts because it preserves context.",
            },
            {
                "title": "Retention tip",
                "body": "If something is sensitive or temporary, document the reference rather than duplicating the artifact unnecessarily.",
            },
        ],
    },
    "notes": {
        "label": "Notes",
        "description": "Narrative context, target notes, findings, and retrospectives.",
        "icon": "NT",
        "empty_message": "No notes yet. Targets and findings give you an easy place to start documenting context.",
        "subfolders": {
            "targets": "Target-specific notes and scoping context.",
            "findings": "Confirmed observations worth carrying forward.",
            "ideas": "Hypotheses, next steps, or open questions.",
            "retros": "After-action summaries or lessons learned.",
        },
        "workflow_notes": [
            "Targets is best for context; findings is best for evidence-backed observations.",
            "Ideas should be cheap and messy so you do not lose momentum while exploring.",
            "Retros are valuable for improving future workflows, not just documenting the past.",
        ],
        "section_cards": [
            {
                "title": "Narrative glue",
                "body": "Notes connect everything else. They turn isolated artifacts into a coherent working story.",
            },
            {
                "title": "Keep momentum",
                "body": "Use ideas freely. A tool feels more useful when it captures unfinished thinking instead of forcing polish too early.",
            },
        ],
    },
    "scripts": {
        "label": "Scripts",
        "description": "Helper scripts, automation snippets, recon helpers, and escalation aids.",
        "icon": "SH",
        "empty_message": "No scripts yet. Recon, helpers, and automation are ready for future tooling.",
        "subfolders": {
            "recon": "Small scripts for discovery, enumeration, or parsing.",
            "privesc": "Privilege-escalation helpers or local enumeration aids.",
            "helpers": "Utility snippets that do not fit another category.",
            "automation": "Workflow automation or repeatable task runners.",
        },
        "workflow_notes": [
            "Keep recon scripts small and composable so they remain easy to trust.",
            "Automation is a good place for repeatable chores that save time across many sessions.",
            "Helpers often deserve tiny README notes so you remember their inputs and outputs.",
        ],
        "section_cards": [
            {
                "title": "Low-friction automation",
                "body": "Scripts become much easier to maintain when their role is visible from the folder name alone.",
            },
            {
                "title": "Future-proofing",
                "body": "Separating helpers from automation keeps experimental snippets from cluttering polished task runners later.",
            },
        ],
    },
}
