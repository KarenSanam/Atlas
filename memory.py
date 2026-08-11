import json
import os


MEMORY_FILE = "user_memory.json"


def load_memory():

    if os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return {
        "name": "",
        "facts": []
    }



def save_memory(memory):

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:

        json.dump(
            memory,
            file,
            ensure_ascii=False,
            indent=2
        )



def set_name(name):

    memory = load_memory()

    memory["name"] = name

    save_memory(memory)



def add_fact(fact):

    memory = load_memory()

    if fact not in memory["facts"]:

        memory["facts"].append(fact)

    save_memory(memory)



def get_facts():

    memory = load_memory()

    return memory["facts"]