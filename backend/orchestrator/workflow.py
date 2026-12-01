
from pathlib import Path

from backend.agents.requirements_agent import RequirementsAgent
from backend.agents.design_agent import DesignAgent
from backend.agents.coding_agent import CodingAgent
from backend.agents.documentation_agent import DocumentationAgent

from backend.tools.code_generator import write_generated_files
from backend.tools.testing_engine import (
    run_static_tests,
    run_debugging_loop,
)


def run_workflow(user_idea):
    """
    Coordinate the complete Code Factory workflow.
    """

    project_root = Path("projects/generated_project").resolve()
    output_dir = project_root / "output"

    output_dir.mkdir(parents=True, exist_ok=True)

    results = {}

    print("\n========== CODE FACTORY ==========")

    # STEP 1: Requirements Agent
    print("\n[1/7] Generating requirements...")

    requirements_agent = RequirementsAgent()
    requirements = requirements_agent.run(user_idea)

    if not requirements:
        raise RuntimeError("Requirements generation failed.")

    (project_root / "requirements.md").write_text(
        requirements,
        encoding="utf-8"
    )

    results["requirements"] = "COMPLETED"

    # STEP 2: Design Agent
    print("\n[2/7] Generating system design...")

    design_agent = DesignAgent()

    design = design_agent.run(
        f"""
        Project Requirements:

        {requirements}

        Create the complete system design.
        """
    )

    if not design:
        raise RuntimeError("Design generation failed.")

    (project_root / "design.md").write_text(
        design,
        encoding="utf-8"
    )

    results["design"] = "COMPLETED"

    # STEP 3: Coding Agent
    print("\n[3/7] Generating source code...")

    coding_agent = CodingAgent()

    generated_code = coding_agent.run(
    f"""
    PROJECT REQUIREMENTS:
    {requirements}

    SYSTEM DESIGN:
    {design}

    Generate a complete but concise project.
    Prioritize essential functionality.
    Avoid unnecessary files and boilerplate.
    """
    ,
    max_tokens=4000
)

    if not generated_code:
        raise RuntimeError("Code generation failed.")

    (project_root / "generated_code.txt").write_text(
        generated_code,
        encoding="utf-8"
    )

    # STEP 4: Code Generator
    print("\n[4/7] Creating project files...")

    created_files = write_generated_files(
        generated_code,
        output_dir
    )

    if not created_files:
        raise RuntimeError("No project files were generated.")

    results["generated_files"] = [
        str(path) for path in created_files
    ]

    # STEP 5: Testing Engine
    print("\n[5/7] Running static tests...")

    try:
        test_results = run_static_tests(output_dir)
        results["testing"] = test_results

        # STEP 6: Debugging Agent
        print("\n[6/7] Running automatic debugging...")

        debugging_results = run_debugging_loop(
            output_dir,
            max_attempts=2
        )

        results["debugging"] = debugging_results

    except Exception as error:
        print("Testing or debugging encountered an error:", error)
        results["testing_error"] = str(error)

    # STEP 7: Documentation Agent
    print("\n[7/7] Generating project documentation...")

    documentation_agent = DocumentationAgent()

    file_list = "\n".join(
        str(path.relative_to(output_dir))
        for path in created_files
    )

    documentation = documentation_agent.run(
        f"""
        PROJECT REQUIREMENTS:
        {requirements}

        SYSTEM DESIGN:
        {design}

        GENERATED PROJECT FILES:
        {file_list}

        Generate the project's README.md.
        Only document features and technologies supported
        by the supplied project information.
        """,
        max_tokens=3000
    )

    if not documentation:
        raise RuntimeError("Documentation generation failed.")

    (output_dir / "README.md").write_text(
        documentation,
        encoding="utf-8"
    )

    results["documentation"] = "COMPLETED"

    print("\n========== WORKFLOW COMPLETED ==========")

    for stage, status in results.items():
        print(f"{stage}: {status if isinstance(status, str) else 'COMPLETED'}")

    print("\nGenerated project location:", output_dir)

    return results
