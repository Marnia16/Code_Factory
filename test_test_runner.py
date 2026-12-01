
from pathlib import Path

from backend.tools.test_runner import validate_javascript


def test_javascript_validation():
    project_dir = Path(
        "projects/generated_project/test_output"
    )

    results = validate_javascript(project_dir)

    print("\nJavaScript Syntax Validation")
    print("----------------------------")

    print(f"Total files: {results['total_files']}")
    print(f"Passed: {len(results['passed'])}")
    print(f"Failed: {len(results['failed'])}")

    print("\nPassed files:")

    for file_path in results["passed"]:
        print(f"PASS: {file_path}")

    print("\nFailed files:")

    for failure in results["failed"]:
        print(f"FAIL: {failure['file']}")
        print(f"Error: {failure['error']}")

    # Save validation results.
    report_file = (
        Path("projects/generated_project")
        / "syntax_report.txt"
    )

    with report_file.open("w", encoding="utf-8") as file:
        file.write("JavaScript Syntax Validation Report\n")
        file.write("===================================\n\n")

        file.write(f"Total files: {results['total_files']}\n")
        file.write(f"Passed: {len(results['passed'])}\n")
        file.write(f"Failed: {len(results['failed'])}\n\n")

        for file_path in results["passed"]:
            file.write(f"PASS: {file_path}\n")

        for failure in results["failed"]:
            file.write(f"\nFAIL: {failure['file']}\n")
            file.write(f"Error: {failure['error']}\n")

    print(f"\nReport saved to: {report_file}")


if __name__ == "__main__":
    test_javascript_validation()
