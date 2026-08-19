from collections import defaultdict


# Temporary in-memory conversation storage
conversation_memory = defaultdict(list)


def add_message(user_id: str, role: str, content: str):
    conversation_memory[user_id].append({
        "role": role,
        "content": content
    })


def get_history(user_id: str):
    return conversation_memory[user_id]


def clear_history(user_id: str):
    conversation_memory[user_id].clear()