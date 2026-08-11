import ollama
import json
import os
import re

from weather import get_weather
from currency import get_exchange_rate
from news import get_news
from memory import load_memory, set_name, add_fact, get_facts


MEMORY_FILE = "memory.json"


def show_menu():

    print("""
========================
        ATLAS
========================

1. Weather 🌤️
2. News 📰
3. Currency 💱
4. Memory 🧠
5. Chat 💬
6. Exit 🚪

========================
""")


# Load chat memory

if os.path.exists(MEMORY_FILE):

    with open(MEMORY_FILE, "r", encoding="utf-8") as file:
        messages = json.load(file)

else:

    messages = []



if not messages:

    messages.append(
        {
            "role": "system",
            "content": """
You are Atlas, a personal AI assistant.

Be helpful, polite and clear.
"""
        }
    )



while True:


    show_menu()

    choice = input("Choose: ")



    # =====================
    # Weather
    # =====================

    if choice == "1":

        city = input("Enter city: ")

        print(
            "Atlas:",
            get_weather(city)
        )


    # =====================
    # News
    # =====================

    elif choice == "2":

        topic = input(
            "Enter news topic: "
        )


        if topic.strip() == "":
            topic = "technology"


        print(
            "Atlas:",
            get_news(topic)
        )



    # =====================
    # Currency
    # =====================

    elif choice == "3":

        text = input(
            "Example: 100 EUR to USD: "
        )


        text = text.upper()


        numbers = re.findall(
            r"\d+",
            text
        )


        currencies = re.findall(
            r"\b[A-Z]{3}\b",
            text
        )


        if len(numbers) >= 1 and len(currencies) >= 2:


            result = get_exchange_rate(
                float(numbers[0]),
                currencies[0],
                currencies[1]
            )


            print(
                "Atlas:",
                result
            )

        else:

            print(
                "Atlas: Invalid format."
            )



    # =====================
    # Memory
    # =====================

    elif choice == "4":


        while True:

            print("""
--------- Memory ---------

1. Set my name
2. Add memory
3. Show memories
4. Back

--------------------------
""")


            memory_choice = input(
                "Choose: "
            )


            if memory_choice == "1":

                name = input(
                    "My name is: "
                )


                set_name(name)


                print(
                    "Atlas: Name saved."
                )



            elif memory_choice == "2":

                fact = input(
                    "Memory: "
                )


                add_fact(fact)


                print(
                    "Atlas: Memory saved."
                )



            elif memory_choice == "3":

                memory = load_memory()


                print(
                    "Name:",
                    memory.get("name")
                )


                print(
                    "Facts:"
                )


                for fact in get_facts():

                    print(
                        "-",
                        fact
                    )



            elif memory_choice == "4":

                break



    # =====================
    # Chat
    # =====================

    elif choice == "5":


        while True:


            user_input = input(
                "You (type exit to return): "
            )


            if user_input.lower() == "exit":

                break



            # Name memory

            if "my name is" in user_input.lower():

                name = user_input.lower().replace(
                    "my name is",
                    ""
                ).strip()


                set_name(name)


                print(
                    f"Atlas: Nice to meet you {name}. I will remember your name."
                )

                continue



            # Recall memory

            if "what is my name" in user_input.lower():


                memory = load_memory()


                if memory.get("name"):

                    print(
                        "Atlas: Your name is",
                        memory["name"]
                    )

                else:

                    print(
                        "Atlas: I don't know your name yet."
                    )


                continue



            # =====================
            # Smart Memory
            # =====================

            memory_keywords = [
                "my name is",
                "i like",
                "i love",
                "i prefer",
                "my favorite",
                "my goal",
                "i want to",
                "i am learning",
                "i study",
                "i work as"
            ]

            should_check_memory = any(
                keyword in user_input.lower()
                for keyword in memory_keywords
            )

            if should_check_memory:

                check = ollama.chat(

                    model="qwen2.5:0.5b",

                    messages=[
                        {
                            "role": "user",
                            "content": f"""
Should this be saved as long term user memory?

Save:
- interests
- skills
- goals
- preferences
- important personal information

Do not save:
- greetings
- questions
- temporary events
- casual conversation

Message:
{user_input}

Answer only YES or NO.
"""
                        }
                    ]
                )

                decision = (
                    check["message"]["content"]
                    .strip()
                    .upper()
                )

                if decision.startswith("YES"):

                    add_fact(user_input)

                    print("Atlas: I'll remember that.")

                    continue



            # Normal chat

            messages.append(
                {
                    "role": "user",
                    "content": user_input
                }
            )


            response = ollama.chat(

                model="qwen2.5:0.5b",

                messages=messages
            )


            answer = response["message"]["content"]


            messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )


            with open(
                MEMORY_FILE,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    messages,
                    file,
                    ensure_ascii=False,
                    indent=2
                )


            print(
                "Atlas:",
                answer
            )



    # =====================
    # Exit
    # =====================

    elif choice == "6":

        print(
            "Atlas: Goodbye!"
        )

        break



    else:

        print(
            "Atlas: Invalid choice."
        )