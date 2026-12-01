
from pathlib import Path
from unittest import result

from backend.tools.testing_engine import run_debugging_loop


def test_automatic_debugging():

    project_root = Path(
        "projects/generated_project/debug_loop_test"
    )

    backend_dir = project_root / "backend"
    frontend_dir = project_root / "frontend"

    backend_dir.mkdir(parents=True, exist_ok=True)
    frontend_dir.mkdir(parents=True, exist_ok=True)

    # Create an intentionally broken JavaScript file.
    broken_file = backend_dir / "broken.js"

    broken_file.write_text(
        "function greet(name) {\n"
        "    console.log('Hello ' + name;\n"
        "}\n",
        encoding="utf-8"
    )

    # Create a valid frontend file.
    valid_file = frontend_dir / "valid.js"

    valid_file.write_text(
        "function add(a, b) {\n"
        "    return a + b;\n"
        "}\n",
        encoding="utf-8"
    )

    print("\n========== AUTOMATIC DEBUGGING TEST ==========")

    results = run_debugging_loop(
        project_root,
        max_attempts=2
    )

    print("\n========== FINAL RESULTS ==========")

    for project_name, project_results in results.items():
        print(f"\n{project_name.upper()}")

        for result in project_results:
            print("Status:", result["status"])
            print("\nAgent's proposed correction:")
            print(result["agent_response"])

    print("\nCorrected backend file:")
    print(broken_file.read_text(encoding="utf-8"))

    print("===================================")


if __name__ == "__main__":
    test_automatic_debugging()
