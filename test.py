import time
from rich.live import Live
from rich.panel import Panel
from rich.text import Text
from rich.console import Console
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, Grid
from textual.widgets import Static, Button

# --- Phase 1: Die Intro-Animation (Rich) ---
def play_intro():
    console = Console()
    frames = [
        "========================================",
        "========================================\n  ====================================",
        "========================================\n  ====================================\n    ================================",
        "========================================\n  ==================================----\n    ----------------------------",
        "----------------------------------------\n  ------------------------------------\n    --------------------------------",
        "        ------------------------\n          --------------------\n            ----------------",
        "                    --\n                    --"
    ]
    
    console.clear()
    with Live(console=console, refresh_per_second=12, screen=False) as live:
        for frame in frames:
            content = Text(frame, style="bold red")
            live.update(Panel(content, border_style="red", expand=False))
            time.sleep(0.1)
        
        time.sleep(0.1)
        logo_text = "\n     V O I D   T O O L S     \n"
        logo = Text(logo_text, style="bold red")
        live.update(Panel(logo, border_style="red", title="[SYSTEM ONLINE]", expand=False))
        time.sleep(1.2)
    console.clear()

# --- Phase 2: Das Haupt-Interface (Textual) ---
class VoidToolApp(App):
    # Integriertes CSS für das rot-schwarze Design aus dem Video
    CSS = """
    Screen {
        background: #0f0f0f;
    }
    
    #sidebar {
        width: 30%;
        height: 100%;
        border: solid red;
        background: #141414;
        padding: 1;
    }
    
    #main-panel {
        width: 70%;
        height: 100%;
        border: solid red;
        background: #0f0f0f;
        padding: 1;
    }
    
    .sidebar-title {
        text-align: center;
        color: red;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .menu-btn {
        width: 100%;
        margin-bottom: 1;
        background: #1a1a1a;
        color: white;
        border: none;
    }
    
    .menu-btn:focus {
        background: red;
        color: black;
        text-style: bold;
    }
    
    #button-grid {
        layout: grid;
        grid-size: 2 4;
        grid-gutter: 1;
        margin-top: 1;
    }
    
    .action-btn {
        background: #1a1a1a;
        color: red;
        border: tall #333333;
        height: 3;
    }
    
    .action-btn:focus {
        background: red;
        color: white;
        border: tall white;
    }
    
    #status-bar {
        background: #141414;
        color: red;
        dock: bottom;
        height: 1;
        text-align: center;
    }
    """

    def compose(self) -> ComposeResult:
        with Horizontal():
            # Linke Spalte: Navigation und Monitor-Bereich
            with Vertical(id="sidebar"):
                yield Static("KATEGORIEN", classes="sidebar-title")
                yield Button("HOME", classes="menu-btn")
                yield Button("OSINT", classes="menu-btn")
                yield Button("ATTACK", classes="menu-btn")
                yield Button("NETWORK", classes="menu-btn")
                yield Button("UTILS", classes="menu-btn")
                yield Static("\n\nMONITOR\nUser: Admin\nStatus: Active\nThreads: 12", style="color: gray;")
            
            # Rechte Spalte: Dynamisches Hauptfeld mit Kacheln
            with Vertical(id="main-panel"):
                yield Static("PROJEKT MODULE", classes="sidebar-title")
                with Grid(id="button-grid"):
                    yield Button("Doxbin Check", classes="action-btn")
                    yield Button("Name Finder", classes="action-btn")
                    yield Button("Number Info", classes="action-btn")
                    yield Button("Email Info", classes="action-btn")
                    yield Button("IP Lookup", classes="action-btn")
                    yield Button("Port Scanner", classes="action-btn")
                    yield Button("Hash Cracker", classes="action-btn")
                    yield Button("QR Generator", classes="action-btn")
                    
        yield Static("VOID-TOOLS v1.0.0 | Beenden mit STRG+C", id="status-bar")

if __name__ == "__main__":
    # Zuerst die Animation abspielen
    play_intro()
    # Danach die vollständige TUI-App laden
    app = VoidToolApp()
    app.run()