
from pathlib import Path

from backend.agents.testing_agent import TestingAgent


def test_testing_agent():
    project_dir = Path("projects/generated_project")

    requirements_file = project_dir / "requirements.md"
    design_file = project_dir / "design.md"
    source_dir = project_dir / "test_output"

    if not requirements_file.exists():
        raise FileNotFoundError("requirements.md not found.")

    if not design_file.exists():
        raise FileNotFoundError("design.md not found.")

    if not source_dir.exists():
        raise FileNotFoundError("Generated source directory not found.")

    requirements = requirements_file.read_text(
        encoding="utf-8"
    )

    design = design_file.read_text(
        encoding="utf-8"
    )

    source_files = []

    for file_path in sorted(source_dir.rglob("*")):
        if file_path.is_file():
            relative_path = file_path.relative_to(source_dir)

            content = file_path.read_text(
                encoding="utf-8",
                errors="replace",
            )

            source_files.append(
                f"FILE: {relative_path}\n"
                f"```text\n{content}\n```"
            )

    if not source_files:
        raise ValueError("No generated source files found.")

    batch_size = 1

    agent = TestingAgent()
    reports = []
    successful_reviews = 0

    report_file = project_dir / "testing_report.md"

    for index in range(0, len(source_files), batch_size):
        batch = source_files[index:index + batch_size]
        batch_number = (index // batch_size) + 1

        prompt = f"""
Review the following generated source file.

REQUIREMENTS:
{requirements}

SYSTEM DESIGN:
{design}

SOURCE FILE:
{"".join(batch)}

Check for:
- Incorrect or missing functionality
- Potential bugs and runtime errors
- Security concerns
- Inconsistencies with requirements or design
- Recommended test cases

Do not claim that tests were executed.
Review only the provided source file.

Return a concise report with:
1. File reviewed
2. Potential issues
3. Security concerns
4. Recommended test cases
5. Status: PASS, PASS WITH WARNINGS, or FAIL
"""

        print(f"Reviewing batch {batch_number}...")

        response = agent.run(
            prompt,
            max_tokens=1000,
        )

        if response:
            successful_reviews += 1
            report_content = response
        else:
            print(
                f"Warning: Batch {batch_number} "
                "returned an empty response."
            )

            report_content = (
                "No review was returned for this file. "
                "Manual review is required."
            )

        # Append this batch exactly once.
        reports.append(
            f"# Batch {batch_number}\n\n{report_content}"
        )

        # Save the report after every batch.
        combined_report = "\n\n---\n\n".join(reports)

        report_file.write_text(
            combined_report,
            encoding="utf-8",
        )

        print(f"Batch {batch_number} report saved.")

    print(f"\nTesting report saved to: {report_file}")
    print(f"Total batches processed: {len(reports)}")
    print(f"Successful reviews: {successful_reviews}")
    print(
        f"Empty responses: "
        f"{len(reports) - successful_reviews}"
    )


if __name__ == "__main__":
    test_testing_agent()
