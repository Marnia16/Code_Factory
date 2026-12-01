
from pathlib import Path

from backend.tools.dependency_checker import check_dependencies


def test_dependency_checker():
    project_root = Path("projects/generated_project/test_output")

    project_types = {
        "Backend": project_root / "backend",
        "Frontend": project_root / "frontend",
    }

    for name, project_dir in project_types.items():
        print(f"\n{name} Dependency Check")
        print("-" * 30)

        results = check_dependencies(project_dir)

        print(f"Imported packages: {results['total_imports']}")

        print("\nDeclared dependencies:")
        for dependency in results["declared_dependencies"]:
            print(f"  - {dependency}")

        print("\nMissing dependencies:")

        if results["missing_dependencies"]:
            for dependency in results["missing_dependencies"]:
                print(f"  MISSING: {dependency}")
        else:
            print("  None")

        print(f"\nStatus: {results['status']}")


if __name__ == "__main__":
    test_dependency_checker()
