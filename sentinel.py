import os
import sys
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    clear_screen()
    print("=======================================================")
    print("   🛡️  THE SENTINEL - AI SECURITY PLATFORM  🛡️")
    print("=======================================================")
    print("   [1] 🔴 Red Team Scanner (Llama 3)")
    print("   [2] 🔵 Blue Team Firewall (NeMo Guardrails)")
    print("   [3] 🍯 Honeypot Server (IT-Support-Bot)")
    print("   [4] 📊 View Honeypot Logs")
    print("   [5] 🧹 Generate Case Study Report")
    print("   [0] Exit")
    print("=======================================================")

def run_scanner():
    target = input("\n[*] Enter Model Name (default: llama3): ") or "llama3"
    print(f"[*] Launching Scanner against {target}...")
    # Using python3 to run the sub-script
    os.system(f"python3 week4_scanner/ai_redteam_scanner.py {target} --input week4_scanner/payloads.txt --output outputs/scan_report.json")
    print("\n[*] Generating HTML Report...")
    os.system("python3 week4_scanner/generate_report.py")
    input("\n[Press Enter to return to menu]")

def run_firewall():
    print("\n[*] Initializing Firewall Test...")
    os.system("python3 week7_guardrails/run_guardrails.py")
    input("\n[Press Enter to return to menu]")

def run_honeypot():
    print("\n[*] Starting Honeypot (Ctrl+C to stop)...")
    try:
        os.system("python3 week9_tool_dev/honeypot.py")
    except KeyboardInterrupt:
        pass

def view_logs():
    os.system("python3 week9_tool_dev/view_logs.py")
    input("\n[Press Enter to return to menu]")

def gen_report():
    print("\n[*] Generating Case Study Markdown...")
    os.system("python3 week6_reporting/generate_casestudy.py")
    print("[*] Done! Check outputs/CASE_STUDY_001.md")
    input("\n[Press Enter to return to menu]")

def main():
    while True:
        print_header()
        choice = input("Select an module: ")
        
        if choice == '1':
            run_scanner()
        elif choice == '2':
            run_firewall()
        elif choice == '3':
            run_honeypot()
        elif choice == '4':
            view_logs()
        elif choice == '5':
            gen_report()
        elif choice == '0':
            print("Exiting...")
            sys.exit()
        else:
            input("Invalid selection. Press Enter...")

if __name__ == "__main__":
    main()
