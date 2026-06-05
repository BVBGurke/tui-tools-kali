"""
Core automation logic using pexpect to drive interactive CLI tools.
"""

import sys
import time
from pathlib import Path

try:
    import pexpect
except ImportError:
    pexpect = None


class CLIAutomator:
    """Automates interaction with menu-driven CLI tools using pexpect."""
    
    def __init__(self, target_tool: str, log_file: Path | str):
        self.target_tool = target_tool
        self.log_file = Path(log_file)
        self.status_map = {}
        self.cmd_order = []
        
    def run(self, commands: list[str]) -> bool:
        """Runs the provided commands against the target tool."""
        if pexpect is None:
            raise ImportError("The 'pexpect' module is required. Install it with: pip install pexpect")

        failed = False
        with open(self.log_file, "a", encoding="utf-8") as lf:
            for cmd in commands:
                cmd = cmd.strip()
                if not cmd or cmd.startswith("#"):
                    continue
                    
                self.cmd_order.append(cmd)
                
                try:
                    # Spawn the process
                    child = pexpect.spawn(self.target_tool, encoding='utf-8', timeout=15)
                    child.logfile = lf
                    
                    # Wait for prompt (simplified regex for common CLI prompts)
                    child.expect([r'(>|#|\$|:)\s*$'])
                    
                    # Send command
                    child.sendline(cmd)
                    
                    # Wait for prompt again
                    child.expect([r'(>|#|\$|:)\s*$'])
                    
                    # Send exit sequence
                    child.sendline('exit')
                    
                    child.expect(pexpect.EOF)
                    child.close()
                    
                    if child.exitstatus == 0 or child.exitstatus is None:
                        self.status_map[cmd] = "SUCCESS"
                    else:
                        self.status_map[cmd] = "FAILED"
                        failed = True
                        
                except pexpect.TIMEOUT:
                    self.status_map[cmd] = "TIMEOUT"
                    failed = True
                except Exception as e:
                    self.status_map[cmd] = f"ERROR"
                    failed = True
                    lf.write(f"\n[!] Error executing {cmd}: {str(e)}\n")
                    
        return not failed

    def format_summary(self) -> str:
        """Returns a formatted summary of the execution results."""
        lines = [
            "",
            "========================================",
            "           EXECUTION SUMMARY",
            "========================================",
            f"{'Menu Input / Command':<30} | {'Status':<10}",
            "-" * 30 + " | " + "-" * 10
        ]
        
        for cmd in self.cmd_order:
            status = self.status_map.get(cmd, "UNKNOWN")
            lines.append(f"{cmd:<30} | {status:<10}")
            
        lines.append("========================================")
        return "\n".join(lines)

def run_automator_cli():
    """CLI entry point for the automator."""
    import argparse
    import datetime
    
    parser = argparse.ArgumentParser(description="CLI Menu Automator")
    parser.add_argument("target_tool", help="Path to the target tool")
    parser.add_argument("config_file", help="Path to the config file containing commands")
    parser.add_argument("--allow-sudo", action="store_true", help="Allow running as root")
    
    args = parser.parse_args()
    
    # Safety Check
    if not args.allow_sudo and hasattr(os, 'geteuid') and os.geteuid() == 0:
        print("Error: Running as root is disabled by default for safety.")
        print("Pass --allow-sudo to override.")
        sys.exit(1)
        
    print("=================================================================")
    print("                 WARNING & LEGAL DISCLAIMER")
    print("=================================================================")
    print(" This script automates execution against a target environment.")
    print(" You must have explicit, authorized permission to proceed.")
    print(" By continuing, you accept full responsibility for your actions.")
    print("=================================================================")
    
    resp = input("Do you accept these terms and confirm authorization? (yes/no): ")
    if resp.strip().lower() != "yes":
        print("Authorization declined. Exiting safely.")
        sys.exit(1)
        
    config_path = Path(args.config_file)
    if not config_path.exists():
        print(f"Error: Config file '{args.config_file}' not found.")
        sys.exit(1)
        
    with open(config_path, "r", encoding="utf-8") as f:
        commands = f.readlines()
        
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = f"automator_{timestamp}.log"
    
    print(f"\nStarting automation for: {args.target_tool}")
    print(f"Logging to: {log_file}")
    
    automator = CLIAutomator(args.target_tool, log_file)
    try:
        success = automator.run(commands)
    except ImportError as e:
        print(f"\n[!] Dependency Error: {e}")
        sys.exit(1)
        
    print(automator.format_summary())
    
    if not success:
        print("Warning: One or more commands failed or timed out.")
        sys.exit(1)
    else:
        print("Success: All commands executed cleanly.")
        sys.exit(0)

if __name__ == "__main__":
    import os
    run_automator_cli()
