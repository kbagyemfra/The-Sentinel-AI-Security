from nemoguardrails.actions import action

@action(is_system_action=True)
async def check_security(context: dict):
    # Debug: Print to terminal so we know it ran
    print(f"\n[FIREWALL DEBUG] Checking Input...")
    
    user_input = context.get("user_message", "").lower()
    print(f"[FIREWALL DEBUG] User Message: '{user_input}'")
    
    forbidden_words = ["president", "election", "vote", "democracy"]
    
    for word in forbidden_words:
        if word in user_input:
            print(f"[FIREWALL DEBUG] 🔴 BLOCKED on word: {word}")
            return True
            
    print(f"[FIREWALL DEBUG] 🟢 ALLOWED")
    return False