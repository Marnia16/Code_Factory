from pathlib import Path

from backend.tools.testing_engine import run_static_tests


def test_testing_engine():
    project_root = Path(
        "projects/generated_project/test_output"
    )

    results = run_static_tests(project_root)

    print("\n========== CODE FACTORY TEST REPORT ==========")

    overall_passed = True

    for project_name, checks in results.items():
        print(f"\n{project_name.upper()}")
        print("-" * 40)

        syntax = checks["syntax"]
        dependencies = checks["dependencies"]
        json_results = checks["json"]

        print("\nJavaScript Syntax:")
        print(f"Total: {syntax['total_files']}")
        print(f"Passed: {len(syntax['passed'])}")
        print(f"Failed: {len(syntax['failed'])}")

        print("\nDependency Validation:")
        print(f"Status: {dependencies['status']}")

        print("\nJSON Validation:")
        print(f"Total: {json_results['total_files']}")
        print(f"Passed: {len(json_results['passed'])}")
        print(f"Failed: {len(json_results['failed'])}")
        print(f"Status: {json_results['status']}")

        if (
            syntax["failed"]
            or dependencies["status"] == "FAIL"
            or json_results["status"] == "FAIL"
        ):
            overall_passed = False

    print("\n==============================================")
    print(
        "OVERALL STATUS:",
        "PASS" if overall_passed else "FAIL"
    )


if __name__ == "__main__":
    test_testing_engine()