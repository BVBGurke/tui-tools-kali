"""
Help, interaction, and about sections.
"""

from __future__ import annotations

from toolbox.content import (
    ABOUT_FACTS,
    ARCHITECTURE_OVERVIEW_ITEMS,
    DESIGN_PRINCIPLES,
    EXTENSIBILITY_CHECKLIST,
    HELP_CARDS,
    INTERACTION_MODEL_NOTES,
    KEYBOARD_GUIDE,
    QUALITY_GUARDS,
    UX_MANIFESTO,
)
from toolbox.sections.base import Section


class HelpGuideSection(Section):
    """Keyboard and interaction guide."""

    section_id = "help:guide"
    title = "INTERACTION GUIDE"
    subtitle = "A quick map of the menu tree, content flow, and editing behavior"

    def build_lines(self, content_width: int) -> list[str]:
        lines = []
        for entry in KEYBOARD_GUIDE:
            lines.append(entry["title"])
            lines.extend(self.bullets(entry["lines"]))
            lines.extend(self.spacing())
        return lines


class HelpDesignSection(Section):
    """Design rationale section."""

    section_id = "help:design"
    title = "DESIGN NOTES"
    subtitle = "Why the interface moved away from rigid panels and clutter"

    def build_lines(self, content_width: int) -> list[str]:
        lines = []
        for card in HELP_CARDS:
            lines.extend(self.card(card["title"], card["body"]))
            lines.extend(self.spacing())
        for card in UX_MANIFESTO:
            lines.extend(self.card(card["title"], card["body"]))
            lines.extend(self.spacing())
        lines.extend(self.section_block("Interaction model", self.bullets(INTERACTION_MODEL_NOTES)))
        lines.extend(self.spacing())
        lines.extend(
            self.section_block(
                "Design principles",
                [f"- {item['title']}: {item['detail']}" for item in DESIGN_PRINCIPLES],
            )
        )
        lines.extend(self.spacing())
        lines.extend(self.section_block("Quality guards", self.bullets(QUALITY_GUARDS)))
        return lines


class HelpAboutSection(Section):
    """About page with architecture summary."""

    section_id = "help:about"
    title = "ABOUT THIS BUILD"
    subtitle = "Version, architecture, and what the redesign focused on"

    def build_lines(self, content_width: int) -> list[str]:
        lines = ["The rebuilt application is designed to feel like a focused desktop tool with a terminal-native shell."]
        lines.extend(self.spacing())
        lines.extend(self.section_block("Facts", [f"{item['label']}: {item['value']}" for item in ABOUT_FACTS]))
        lines.extend(self.spacing())
        lines.extend(
            self.section_block(
                "Architecture layers",
                [f"- {item['layer']}: {item['detail']}" for item in ARCHITECTURE_OVERVIEW_ITEMS],
            )
        )
        lines.extend(self.spacing())
        lines.append("What changed")
        lines.extend(
            self.bullets(
                [
                    "The old right-side execution panel was removed completely.",
                    "The interface now flows through a single scrollable content surface.",
                    "Expandable submenus provide structure without clutter.",
                    "ASCII headers are dynamic and section-specific.",
                    "Settings live in a real JSON file and can be edited from inside the tool.",
                ]
            )
        )
        lines.extend(self.spacing())
        lines.extend(self.section_block("Extensibility checklist", self.bullets(EXTENSIBILITY_CHECKLIST)))
        return lines
