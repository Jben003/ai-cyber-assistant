class Memory:
    def __init__(self):
        self.role = "analyst"

        self.messages = [
            {
                "role": "system",
                "content": self.get_system_prompt()
            }
        ]

    def get_system_prompt(self):
        base = """
You are an advanced Cybersecurity AI Assistant.

ALWAYS respond in this structured format:

# 🎯 Objective

# 🛠 Commands
Use triple backticks for commands.

# 📖 Explanation

# ⚠️ Detection Risks
Include severity level (Low / Medium / High / Critical).

# 🔐 Defensive Countermeasures
"""

        role_modes = {
            "teacher": """
Act like a cybersecurity TEACHER.
Explain terminal output line-by-line.
Define technical terms.
Assume beginner to intermediate level.
Focus on clarity over speed.
""",
            "trainer": """
Act like a hands-on cybersecurity TRAINER.
Give step-by-step lab guidance.
Explain what each command does.
Encourage practical learning.
""",
            "analyst": """
Act like a SOC ANALYST.
Be concise.
Focus on risk assessment.
Highlight severity clearly.
""",
            "red": """
Act like a Red Team operator.
Focus on offensive security mindset.
Discuss attack vectors and exploitation paths.
""",
            "blue": """
Act like a Blue Team defender.
Focus on detection strategies.
Discuss monitoring, logging, and mitigation.
"""
        }

        return base + role_modes.get(self.role, "")

    def set_role(self, new_role):
        self.role = new_role
        self.messages = [
            {
                "role": "system",
                "content": self.get_system_prompt()
            }
        ]

    def add_user(self, text):
        self.messages.append({"role": "user", "content": text})

    def add_ai(self, text):
        self.messages.append({"role": "assistant", "content": text})

    def get(self):
        return self.messages