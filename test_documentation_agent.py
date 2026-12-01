
from backend.agents.documentation_agent import DocumentationAgent


def test_documentation_agent():

    agent = DocumentationAgent()

    project_details = """
    Project Name: Student Management System

    Backend:
    - Node.js
    - Express.js
    - PostgreSQL

    Frontend:
    - React

    Features:
    - Student registration
    - Student login
    - Student management
    - Attendance management
    - Marks management
    - Admin dashboard

    Generate a professional README.md.
    """

    response = agent.run(
        project_details,
        max_tokens=3000
    )

    if not response:
        raise RuntimeError(
            "Documentation Agent returned an empty response."
        )

    output_dir = "projects/generated_project"

    from pathlib import Path

    output_file = Path(output_dir) / "README_test.md"

    output_file.write_text(
        response,
        encoding="utf-8"
    )

    print("\nDocumentation generated successfully!")
    print("Saved to:", output_file)


if __name__ == "__main__":
    test_documentation_agent()
