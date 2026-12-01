
from backend.agents.coding_agent import CodingAgent

agent = CodingAgent()

prompt = """
Create a simple Python calculator.

Generate exactly one file using this format:

FILE: calculator.py
```python
def add(a, b):
    return a + b
```
"""

print("Testing Coding Agent...")

response = agent.run(prompt, max_tokens=2000)

print("\n--- CODING AGENT RESPONSE ---")
print(repr(response))
