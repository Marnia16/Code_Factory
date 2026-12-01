
from pathlib import Path

from backend.tools.json_validator import validate_json_files
from backend.tools.test_runner import validate_project_code
from backend.tools.dependency_checker import check_dependencies
from backend.tools.debugging_tool import debug_and_fix


def discover_project_directories(project_root):
    project_root = Path(project_root).resolve()

    if not project_root.exists():
        raise FileNotFoundError(
            f"Project directory not found: {project_root}"
        )

    directories = {}

    for folder in ["backend", "frontend"]:
        candidate = project_root / folder

        if candidate.is_dir():
            directories[folder] = candidate

    # If the generated project doesn't use standard folders,
    # test its root directory instead.
    if not directories:
        directories["project"] = project_root

    return directories


def run_static_tests(project_root):
    project_root = Path(project_root).resolve()
    results = {}

    projects = discover_project_directories(project_root)

    for name, project_dir in projects.items():
        print(f"\nRunning tests for {name}...")

        syntax_results = validate_project_code(project_dir)
        json_results = validate_json_files(project_dir)

        package_file = project_dir / "package.json"

        if package_file.exists():
            dependency_results = check_dependencies(project_dir)
        else:
            dependency_results = {
                "status": "SKIPPED",
                "reason": "No package.json found."
            }

        results[name] = {
            "syntax": syntax_results,
            "dependencies": dependency_results,
            "json": json_results,
        }

    return results


def run_debugging_loop(project_root, max_attempts=2):
    project_root = Path(project_root).resolve()
    results = {}

    projects = discover_project_directories(project_root)

    for name, project_dir in projects.items():
        print(f"\nChecking {name} for errors...")
        results[name] = []

        for attempt in range(1, max_attempts + 1):
            syntax_results = validate_project_code(project_dir)

            if not syntax_results["failed"]:
                print(f"{name}: No JavaScript syntax errors.")
                break

            for error in syntax_results["failed"]:
                file_path = Path(error["file"])
                relative_path = file_path.relative_to(project_dir)
                original_code = file_path.read_text(encoding="utf-8")

                error_details = f"""
Project: {name}

Affected File: {relative_path}

Original File Content:
{original_code}

Error Details:
{error['error']}

Task:
1. Analyze the original source code.
2. Identify the exact syntax error.
3. Make the smallest possible correction.
4. Preserve all existing functions and functionality.
5. Return the complete corrected file.
"""

                print(
                    f"\nDebugging {relative_path} "
                    f"(Attempt {attempt}/{max_attempts})..."
                )

                try:
                    result = debug_and_fix(
                        error_details,
                        project_dir,
                        str(relative_path)
                    )
                    results[name].append(result)
                    print("Status:", result["status"])

                except Exception as error:
                    results[name].append({
                        "status": "DEBUGGING_FAILED",
                        "error": str(error),
                        "file": str(relative_path),
                    })
                    print("Debugging failed:", error)

            updated_results = validate_project_code(project_dir)

            if not updated_results["failed"]:
                print(f"\n{name}: All Python and JavaScript syntax checks passed.")
                break

        final_results = validate_project_code(project_dir)

        if final_results["failed"]:
            print(f"\n{name}: Some JavaScript errors remain.")

    return results
