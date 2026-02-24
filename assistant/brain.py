import os
from groq import Groq
from dotenv import load_dotenv
from rich.console import Console

load_dotenv()
console = Console()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    console.print("[bold red]ERROR: GROQ_API_KEY not found in .env[/bold red]")
    exit()

client = Groq(api_key=api_key)

def ask_ai(messages):
    try:
        clean_messages = [
            {"role": msg["role"], "content": str(msg["content"])}
            for msg in messages
        ]

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=clean_messages,
            temperature=0.6,
            max_tokens=1500
        )

        return response.choices[0].message.content

    except Exception as e:
        console.print(f"[bold red]API ERROR:[/bold red] {e}")
        return "# 🎯 Objective\n\nAssistant failed to respond properly.\n\n# 📖 Explanation\n\nCheck API key or network connection."