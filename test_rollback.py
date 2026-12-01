
from pathlib import Path

from backend.tools.debugging_tool import (
    apply_code_fix,
    rollback_file,
)


def test_rollback():

    project_root = Path(
        "projects/generated_project/rollback_test"
    )

    project_root.mkdir(
        parents=True,
        exist_ok=True
    )

    target_file = project_root / "app.py"

    original_code = (
        "def divide(a, b):\n"
        "    return a / b\n"
    )

    # Create original file.
    target_file.write_text(
        original_code,
        encoding="utf-8"
    )

    corrected_response = """
    ```python
    def divide(a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    ```
    """

    # Apply correction and create backup.
    updated_file = apply_code_fix(
        corrected_response,
        project_root,
        "app.py"
    )

    print("\nCorrected file:")
    print(updated_file.read_text(encoding="utf-8"))

    # Restore original file.
    rollback_file(updated_file)

    restored_code = updated_file.read_text(
        encoding="utf-8"
    )

    print("\nRestored file:")
    print(restored_code)

    print(
        "\nRollback successful:",
        restored_code == original_code
    )


if __name__ == "__main__":
    test_rollback()
