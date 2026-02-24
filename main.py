from assistant.brain import ask_ai
from assistant.memory import Memory
from rich.console import Group

from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.spinner import Spinner
from rich.live import Live
from rich.syntax import Syntax
from rich.text import Text

import re
import time

console = Console(markup=True)


# 🎨 Custom Section Coloring
def colorize_sections(text):
    replacements = {
        "# 🎯 Objective": "[bold yellow]🎯 OBJECTIVE[/bold yellow]",
        "# 🛠 Commands": "[bold green]🛠 COMMANDS[/bold green]",
        "# 📖 Explanation": "[bold white]📖 EXPLANATION[/bold white]",
        "# ⚠️ Detection Risks": "[bold red]⚠️ DETECTION RISKS[/bold red]",
        "# 🔐 Defensive Countermeasures": "[bold cyan]🔐 DEFENSIVE COUNTERMEASURES[/bold cyan]",
    }

    for key, value in replacements.items():
        text = text.replace(key, value)

    return text


# 🔥 Proper Code Block Highlighting

def render_with_syntax(text):
    parts = re.split(r"```(.*?)```", text, flags=re.DOTALL)

    renderables = []

    for i, part in enumerate(parts):
        if i % 2 == 0:
            renderables.append(Text.from_markup(part))
        else:
            syntax = Syntax(part.strip(), "bash", theme="monokai", line_numbers=False)
            renderables.append(syntax)

    return Group(*renderables)


# 🚨 Severity Detection
def detect_severity(text):
    text_lower = text.lower()

    if "critical" in text_lower:
        return "[bold red]SEVERITY: CRITICAL[/bold red]"
    elif "high" in text_lower:
        return "[bold red]SEVERITY: HIGH[/bold red]"
    elif "medium" in text_lower:
        return "[bold yellow]SEVERITY: MEDIUM[/bold yellow]"
    elif "low" in text_lower:
        return "[bold green]SEVERITY: LOW[/bold green]"
    else:
        return None


def main():
    console.print("\n[bold green]⚡ CYBER AI ASSISTANT ONLINE[/bold green]")
    console.print("[dim]Type 'exit' to quit[/dim]")
    console.print("[dim]Type 'role <teacher|trainer|analyst|red|blue>' to switch mode[/dim]\n")

    memory = Memory()

    while True:
        user_input = console.input("[bold bright_blue]You ➜ [/bold bright_blue]")

        if user_input.lower() == "exit":
            console.print("[bold red]Session terminated.[/bold red]")
            break

        # 🧠 ROLE SWITCH
        if user_input.lower().startswith("role "):
            parts = user_input.split()

            if len(parts) < 2:
                console.print("[bold red]Please specify a role.[/bold red]")
                continue

            new_role = parts[1].lower()

            if new_role in ["teacher", "trainer", "analyst", "red", "blue"]:
                memory.set_role(new_role)
                console.print(
                    f"[bold green]Role switched to {new_role.upper()} mode.[/bold green]"
                )
            else:
                console.print("[bold red]Invalid role.[/bold red]")

            continue

        memory.add_user(user_input)

        # 🔄 Spinner
        with Live(Spinner("dots", text="Processing..."), refresh_per_second=12):
            time.sleep(0.4)
            reply = ask_ai(memory.get())

        memory.add_ai(reply)

        reply = colorize_sections(reply)
        severity = detect_severity(reply)

        console.print(
            Rule(f"[magenta]Cyber Assistant | Mode: {memory.role.upper()}[/magenta]")
        )

        if severity:
            console.print(Panel(severity, border_style="red"))

        rendered_content = render_with_syntax(reply)

        console.print(
            Panel(
                rendered_content,
                border_style="bright_magenta",
                padding=(1, 2),
            )
        )

        console.print()


if __name__ == "__main__":
    main()