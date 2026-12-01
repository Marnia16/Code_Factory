import json
from pathlib import Path


def validate_json_files(project_dir):
    """
    Validate all JSON files in a project directory.
    """

    project_dir = Path(project_dir).resolve()

    json_files = list(project_dir.rglob("*.json"))

    passed = []
    failed = []

    for file_path in json_files:
        try:
            with file_path.open("r", encoding="utf-8") as file:
                json.load(file)

            passed.append(str(file_path))

        except json.JSONDecodeError as error:
            failed.append({
                "file": str(file_path),
                "error": str(error),
            })

        except OSError as error:
            failed.append({
                "file": str(file_path),
                "error": str(error),
            })

    return {
        "total_files": len(json_files),
        "passed": passed,
        "failed": failed,
        "status": "PASS" if not failed else "FAIL",
    }