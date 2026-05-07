from __future__ import annotations

ASCII_HEADER_STYLES = {
    "boxed": {
        "horizontal": "=",
        "vertical": "|",
        "corner": "+",
    },
    "double": {
        "horizontal": "#",
        "vertical": "#",
        "corner": "#",
    },
    "minimal": {
        "horizontal": "-",
        "vertical": "|",
        "corner": "+",
    },
}

THEME_CHOICES = ("matrix", "amber", "ice", "slate")
LAYOUT_CHOICES = ("balanced", "wide", "compact-menu")
DENSITY_CHOICES = ("comfortable", "compact", "spacious")

DEFAULT_SETTINGS = {
    "theme": "matrix",
    "layout": "balanced",
    "density": "comfortable",
    "menu_width": 30,
    "show_footer_hints": True,
    "show_startup_overview": True,
    "remember_last_section": True,
    "start_section": "dashboard",
    "refresh_interval_ms": 30,
    "smooth_scrolling": True,
    "ascii_header_style": "boxed",
}

WORKSPACE_LAYOUT = {
    "exploits": ["linux", "windows", "web", "local", "research", "drafts"],
    "payloads": ["shells", "web", "staged", "custom", "templates"],
    "scans": ["quick", "full", "notes", "history", "exports"],
    "wordlists": ["users", "passwords", "custom", "merged"],
    "loot": ["creds", "hashes", "files", "reports"],
    "notes": ["targets", "findings", "ideas", "retros"],
    "scripts": ["recon", "privesc", "helpers", "automation"],
}
