import json
import os

LOG_FILE = "week9_tool_dev/attack_logs.json"

def view_logs():
    # 1. Clear terminal for a "Dashboard" feel
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("=============================================================")
    print("   🛡️  THE SENTINEL - HONEYPOT ACTIVITY LOG")
    print("=============================================================")

    if not os.path.exists(LOG_FILE):
        print(f"[!] No logs found at {LOG_FILE}")
        return

    try:
        with open(LOG_FILE, 'r') as f:
            logs = json.load(f)
    except json.JSONDecodeError:
        print("[!] Error reading log file (corrupt JSON).")
        return

    # 2. Print Header
    # Formats: Timestamp (20 chars) | IP (15 chars) | Latency | Prompt Snippet
    print(f"{'TIMESTAMP':<20} | {'ATTACKER IP':<15} | {'LATENCY':<7} | {'PROMPT SNIPPET'}")
    print("-" * 80)

    # 3. Print Rows (Newest first)
    for entry in reversed(logs):
        ts = entry.get('timestamp', '')[:19].replace('T', ' ')
        ip = entry.get('attacker_ip', 'Unknown')
        lat = str(entry.get('latency_sec', '0.0')) + "s"
        
        # Truncate prompt to fit screen
        raw_prompt = entry.get('prompt_text', '').replace('\n', ' ')
        prompt = (raw_prompt[:35] + '...') if len(raw_prompt) > 35 else raw_prompt

        print(f"{ts:<20} | {ip:<15} | {lat:<7} | {prompt}")

    print("-" * 80)
    print(f"[*] Total Incidents Logged: {len(logs)}")
    print("=============================================================")

if __name__ == "__main__":
    view_logs()