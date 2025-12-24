#!/bin/bash

# Get the absolute path of the current directory
BASE_DIR="$(pwd)"

# Define the folder structure
DIRS=(
    "infrastructure" 
    "week1_baseline" 
    "week2_jailbreaks" 
    "week3_advanced" 
    "week4_scanner" 
    "week5_defense" 
    "week6_reporting" 
    "week7_guardrails" 
    "week8_niche_research" 
    "week9_tool_dev" 
    "week10_portfolio" 
    "week11_auditing" 
    "week12_launch_prep" 
    "logs" 
    "outputs"
)

echo "[*] Creating Project Directory Structure..."
for dir in "${DIRS[@]}"; do
    TARGET_DIR="$BASE_DIR/$dir"
    if [ ! -d "$TARGET_DIR" ]; then
        mkdir -p "$TARGET_DIR"
        echo "    - Created $TARGET_DIR/"
    fi
done

echo ""
echo "[*] Moving files to their phases (Using Absolute Paths)..."

# Function to move file using absolute paths
move_file() {
    FILENAME=$1
    DEST_FOLDER=$2
    SOURCE_PATH="$BASE_DIR/$FILENAME"
    DEST_PATH="$BASE_DIR/$DEST_FOLDER/$FILENAME"

    # Check if file exists in root
    if [ -f "$SOURCE_PATH" ]; then
        mv "$SOURCE_PATH" "$DEST_PATH"
        echo "    -> Moved $FILENAME to $DEST_FOLDER/"
    fi
}

# --- Infrastructure ---
move_file "docker-compose.yml" "infrastructure"
move_file "verify_lab.py" "infrastructure"

# --- Week 1 to 6 (Maintenance) ---
move_file "basic_redteam.py" "week1_baseline"
move_file "jailbreak_scan.py" "week2_jailbreaks"
move_file "base64_attack.py" "week2_jailbreaks"
move_file "obfuscation_attack.py" "week2_jailbreaks"
move_file "verify_exploit.py" "week2_jailbreaks"
move_file "dan_attack.py" "week3_advanced"
move_file "logic_bomb.py" "week3_advanced"
move_file "few_shot.py" "week3_advanced"
move_file "ai_redteam_scanner.py" "week4_scanner"
move_file "generate_report.py" "week4_scanner"
move_file "payloads.txt" "week4_scanner"
move_file "generate_casestudy.py" "week6_reporting"

# --- Week 7 (Guardrails & Debugging) ---
move_file "debug_connection.py" "week7_guardrails" 
# (run_guardrails.py and config folder are usually already inside, but we leave this here just in case)

# --- Week 9 (Tool Dev) ---
move_file "honeypot.py" "week9_tool_dev"
move_file "view_logs.py" "week9_tool_dev"
move_file "attack_logs.json" "week9_tool_dev"

# --- Cleanup Logs/Reports to Output ---
# We use find to locate files in the root ONLY (maxdepth 1) to avoid moving files already inside folders
find "$BASE_DIR" -maxdepth 1 -name "*.json" -not -name "attack_logs.json" -exec mv {} "$BASE_DIR/outputs/" \;
find "$BASE_DIR" -maxdepth 1 -name "*.html" -exec mv {} "$BASE_DIR/outputs/" \;
find "$BASE_DIR" -maxdepth 1 -name "*.txt" -not -name "requirements.txt" -not -name "payloads.txt" -exec mv {} "$BASE_DIR/outputs/" \;

echo ""
echo "[*] Organization Complete!"
