
from pathlib import Path

from backend.tools.code_generator import write_generated_files


def test_existing_generated_code():
    generated_code_file = Path(
        "projects/generated_project/generated_code.txt"
    )

    generated_code = generated_code_file.read_text(
        encoding="utf-8"
    )

    output_dir = Path(
        "projects/generated_project/test_output"
    )

    created_files = write_generated_files(
        generated_code,
        output_dir,
    )

    print("\nFiles created from existing response:")

    for file_path in created_files:
        print(f"Created: {file_path}")


if __name__ == "__main__":
    test_existing_generated_code()
