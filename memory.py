import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"tone": "informative", "history": []}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

def update_memory(user_input):
    memory = load_memory()

    if "funny" in user_input:
        memory["tone"] = "humorous"
    elif "professional" in user_input:
        memory["tone"] = "formal"

    memory["history"].append(user_input)
    save_memory(memory)

    return memory