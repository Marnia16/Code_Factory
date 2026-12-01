from pathlib import Path

from backend.tools.debugging_tool import apply_code_fix


def test_debugging_tool():

    project_root = Path(
        "projects/generated_project/debug_test"
    )

    # Create a temporary Python file with an error.
    target_file = project_root / "app.py"
    target_file.parent.mkdir(parents=True, exist_ok=True)

    target_file.write_text(
        "def divide(a, b):\n"
        "    return a / b\n",
        encoding="utf-8"
    )

    # Simulated response from the Debugging Agent.
    response = """
    **Corrected app.py**

    ```python
    def divide(a, b):
        if b == 0:
            raise ValueError("Denominator cannot be zero")
        return a / b
    ```
    """

    updated_file = apply_code_fix(
        response,
        project_root,
        "app.py"
    )

    print("\n========== DEBUGGING TOOL TEST ==========")
    print("Updated file:", updated_file)
    print("\nCorrected code:")
    print(updated_file.read_text(encoding="utf-8"))
    backup_file = updated_file.with_suffix(
    updated_file.suffix + ".backup"
)
    print("Backup created:", backup_file.exists())
    print("=========================================")


if __name__ == "__main__":
    test_debugging_tool()