
from pathlib import Path

from backend.agents.requirements_agent import RequirementsAgent


def test_requirements_agent():
    agent = RequirementsAgent()

    project_idea = (
        "Build a student management system with student registration, "
        "marks management, and attendance tracking."
    )

    response = agent.run(project_idea)
    if response is None:
      raise ValueError("Requirements Agent returned an empty response.")

    output_dir = Path("projects/generated_project")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "requirements.md"
    output_file.write_text(response, encoding="utf-8")

    print(f"Requirements saved to: {output_file}")


if __name__ == "__main__":
    test_requirements_agent()
