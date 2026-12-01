
from pathlib import Path

from backend.agents.design_agent import DesignAgent


def test_design_agent():
    requirements_file = Path(
        "projects/generated_project/requirements.md"
    )

    if not requirements_file.exists():
        raise FileNotFoundError(
            "requirements.md not found. Run the Requirements Agent first."
        )

    requirements = requirements_file.read_text(encoding="utf-8")

    agent = DesignAgent()
    response = agent.run(
        "Create a system design based on these requirements:\n\n"
        + requirements
    )

    if response is None:
        raise ValueError("Design Agent returned an empty response.")

    output_file = Path(
        "projects/generated_project/design.md"
    )

    output_file.write_text(response, encoding="utf-8")

    print(f"Design saved to: {output_file}")


if __name__ == "__main__":
    test_design_agent()
