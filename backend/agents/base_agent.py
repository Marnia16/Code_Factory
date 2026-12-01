
from backend.llm import client, MODEL


class BaseAgent:
    def __init__(self, name, system_prompt):
        self.name = name
        self.system_prompt = system_prompt

    def run(self, user_input, max_tokens=6000):
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": self.system_prompt,
                },
                {
                    "role": "user",
                    "content": user_input,
                },
            ],
            temperature=0.2,
            max_tokens=max_tokens,
        )

        return response.choices[0].message.content
