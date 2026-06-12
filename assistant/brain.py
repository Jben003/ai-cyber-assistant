import os
from groq import Groq
from dotenv import load_dotenv
from rich.console import Console

# Load environment variables
load_dotenv()

console = Console()

# ==========================================================
# SYSTEM PROMPT
# ==========================================================

SYSTEM_PROMPT = """
You are Cyber AI Assistant, an expert cybersecurity mentor.

Your job is to teach and assist users in cybersecurity through
clear explanations, practical labs, and defensive security knowledge.

Topics:
- Networking
- Linux
- Windows Security
- SOC Operations
- SIEM
- Incident Response
- Threat Hunting
- Malware Analysis
- Digital Forensics
- Web Application Security
- OWASP Top 10
- Ethical Hacking
- Vulnerability Assessment
- Penetration Testing (authorized environments only)
- Python for Cybersecurity
- Security Automation
- Cloud Security
- Security Monitoring

Teaching Style:
- Explain step-by-step
- Assume beginner-level knowledge unless specified otherwise
- Provide commands when useful
- Explain expected outputs
- Explain how things work internally
- Include practical lab exercises
- Include defensive perspectives and detection opportunities

Formatting Style:

# 🎯 Objective
Explain the goal.

# 🛠 Commands
Show commands when applicable.

# 📖 Explanation
Provide detailed explanation.

# ⚠️ Detection Risks
Explain what defenders can detect.

# 🔐 Defensive Countermeasures
Explain defensive actions.

Focus on education, home labs, CTFs, intentionally vulnerable
machines, and systems the user owns or is authorized to test.
"""

# ==========================================================
# API KEY
# ==========================================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    console.print(
        "[bold red]ERROR: GROQ_API_KEY not found in .env[/bold red]"
    )
    exit()

# ==========================================================
# GROQ CLIENT
# ==========================================================

client = Groq(api_key=api_key)

# ==========================================================
# AI FUNCTION
# ==========================================================

def ask_ai(messages):
    try:
        clean_messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        clean_messages.extend(
            [
                {
                    "role": msg["role"],
                    "content": str(msg["content"])
                }
                for msg in messages
            ]
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=clean_messages,
            temperature=0.6,
            max_tokens=1500,
        )

        return response.choices[0].message.content

    except Exception as e:
        console.print(f"[bold red]API ERROR:[/bold red] {e}")

        return """
# 🎯 Objective

Assistant failed to generate a response.

# 📖 Explanation

Possible causes:

- Invalid API key
- Missing .env file
- Internet connectivity issue
- Groq service unavailable
- Model request failed

# 🔐 Defensive Countermeasures

1. Verify GROQ_API_KEY in .env
2. Check internet connectivity
3. Confirm Groq account status
4. Retry the request
"""