from pathlib import Path

from backend.tools.debugging_tool import debug_and_fix


def test_debug_and_fix():

    project_root = Path(
        "projects/generated_project/debug_integration_test"
    )

    project_root.mkdir(parents=True, exist_ok=True)

    # Create a file containing an intentional bug.
    target_file = project_root / "app.py"

    target_file.write_text(
        "def divide(a, b):\n"
        "    return a / b\n",
        encoding="utf-8"
    )

    error_details = """
    File: app.py

    Error:
    ZeroDivisionError: division by zero

    Code:
    def divide(a, b):
        return a / b

    Fix the error and provide the complete corrected file.
    """

    result = debug_and_fix(
        error_details,
        project_root,
        "app.py"
    )

    print("\n========== DEBUG AND FIX TEST ==========")
    print("Status:", result["status"])
    print("Updated file:", result["updated_file"])

    print("\nAgent Response:")
    print(result["agent_response"])

    print("\nFinal File Content:")
    print(target_file.read_text(encoding="utf-8"))

    print("========================================")


if __name__ == "__main__":
    test_debug_and_fix()