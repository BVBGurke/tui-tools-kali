#!/usr/bin/env bash

# ==============================================================================
# Interactive Menu Automator & Logger
# ==============================================================================
# This script interacts with menu-driven CLI tools using 'expect'.
# It reads inputs from a configuration file, logs the output, and reports status.

set -euo pipefail

# ------------------------------------------------------------------------------
# 1. Arguments and Help
# ------------------------------------------------------------------------------
usage() {
    echo "Usage: $0 [OPTIONS] <TARGET_TOOL_PATH> <CONFIG_FILE>"
    echo "Options:"
    echo "  --allow-sudo    Permit the script to run as root/sudo if necessary"
    echo "  -h, --help      Show this help text"
    echo ""
    echo "Config file format: One input per line (e.g., 'help', 'version', 'exit')."
    exit 1
}

ALLOW_SUDO=0

while [[ "$#" -gt 0 ]]; do
    case $1 in
        --allow-sudo) ALLOW_SUDO=1; shift ;;
        -h|--help) usage ;;
        -*) echo "Unknown option: $1"; exit 1 ;;
        *) break ;;
    esac
done

if [[ "$#" -ne 2 ]]; then
    usage
fi

TARGET_TOOL="$1"
CONFIG_FILE="$2"

# ------------------------------------------------------------------------------
# 2. Sanity Checks & Safety
# ------------------------------------------------------------------------------
if [[ ! -x "$TARGET_TOOL" && ! $(command -v "$TARGET_TOOL") ]]; then
    echo "Error: Tool '$TARGET_TOOL' is not executable or not in PATH."
    exit 1
fi

if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: Configuration file '$CONFIG_FILE' does not exist."
    exit 1
fi

if [[ $EUID -eq 0 && $ALLOW_SUDO -eq 0 ]]; then
    echo "Error: Script invoked as root without the '--allow-sudo' flag."
    echo "Aborting to prevent accidental system modifications."
    exit 1
fi

if ! command -v expect >/dev/null 2>&1; then
    echo "Error: 'expect' is required but not installed."
    exit 1
fi

# ------------------------------------------------------------------------------
# 3. Mandatory Legal Disclaimer
# ------------------------------------------------------------------------------
echo "================================================================="
echo "                 WARNING & LEGAL DISCLAIMER"
echo "================================================================="
echo " This script automates execution against a target environment."
echo " You must have explicit, authorized permission to proceed."
echo " By continuing, you accept full responsibility for your actions."
echo "================================================================="
read -r -p "Do you accept these terms and confirm authorization? (yes/no): " DISCLAIMER_RESP

if [[ "${DISCLAIMER_RESP,,}" != "yes" ]]; then
    echo "Authorization declined. Exiting safely."
    exit 1
fi

# ------------------------------------------------------------------------------
# 4. Initialization
# ------------------------------------------------------------------------------
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
LOG_FILE="automator_${TIMESTAMP}.log"
echo "Logging all outputs to: $LOG_FILE"
touch "$LOG_FILE"

declare -A STATUS_MAP
declare -a CMD_ORDER
FAILED_FLAG=0

echo -e "\nStarting automation for: $TARGET_TOOL"
echo "----------------------------------------"

# ------------------------------------------------------------------------------
# 5. Core Execution Loop
# ------------------------------------------------------------------------------
# Read the configuration file line by line
while IFS= read -r CMD || [[ -n "$CMD" ]]; do
    # Skip empty lines or comments
    [[ -z "$CMD" || "$CMD" =~ ^# ]] && continue

    echo "[*] Injecting command: $CMD"
    CMD_ORDER+=("$CMD")
    
    # We dynamically generate and evaluate an expect script.
    # It waits for a generic prompt (> or # or $), sends the user's command,
    # then waits for the prompt again to send 'exit'.
    EXPECT_SCRIPT=$(cat <<EOF
log_file -a "$LOG_FILE"
spawn $TARGET_TOOL
set timeout 15

expect {
    -re {.*(>|#|\\\$|:)\s*$} {
        send "$CMD\r"
    }
    timeout { exit 1 }
}

expect {
    -re {.*(>|#|\\\$|:)\s*$} {
        send "exit\r"
    }
    timeout { exit 1 }
}

expect eof
catch wait result
exit [lindex \$result 3]
EOF
)

    if expect -c "$EXPECT_SCRIPT" >/dev/null 2>&1; then
        STATUS_MAP["$CMD"]="SUCCESS"
    else
        STATUS_MAP["$CMD"]="FAILED"
        FAILED_FLAG=1
    fi

done < "$CONFIG_FILE"

# ------------------------------------------------------------------------------
# 6. Summary & Exit
# ------------------------------------------------------------------------------
echo -e "\n========================================"
echo -e "           EXECUTION SUMMARY"
echo -e "========================================"
printf "%-30s | %-10s\n" "Menu Input / Command" "Status"
printf "%-30s | %-10s\n" "------------------------------" "----------"

for CMD in "${CMD_ORDER[@]}"; do
    printf "%-30s | %-10s\n" "$CMD" "${STATUS_MAP[$CMD]}"
done
echo "========================================"

if [[ $FAILED_FLAG -eq 1 ]]; then
    echo "Warning: One or more commands failed or timed out."
    exit 1
else
    echo "Success: All commands executed cleanly."
    exit 0
fi
