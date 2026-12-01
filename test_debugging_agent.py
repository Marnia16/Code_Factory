from backend.agents.debugging_agent import DebuggingAgent


def test_debugging_agent():

    agent = DebuggingAgent()

    error_details = """
    File: app.py

    Error:
    ZeroDivisionError: division by zero

    Code:
    def divide(a, b):
        return a / b

    Task:
    Identify the root cause and provide the corrected code.
    """

    response = agent.run(error_details)

    print("\n========== DEBUGGING AGENT RESPONSE ==========")
    print(response)
    print("===============================================")


if __name__ == "__main__":
    test_debugging_agent()