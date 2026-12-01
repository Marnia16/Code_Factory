
import py_compile
import subprocess
from pathlib import Path


def validate_project_code(project_dir):
    project_dir = Path(project_dir).resolve()

    if not project_dir.exists():
        raise FileNotFoundError(
            f"Project directory not found: {project_dir}"
        )

    results = {
        "total_files": 0,
        "passed": [],
        "failed": [],
    }

    supported_extensions = {".py", ".js"}

    ignored_directories = {
        "venv",
        ".venv",
        ".git",
        "__pycache__",
        "node_modules",
    }

    for file_path in project_dir.rglob("*"):

        if not file_path.is_file():
            continue

        relative_parts = file_path.relative_to(
            project_dir
        ).parts

        if any(
            part in ignored_directories
            for part in relative_parts
        ):
            continue

        if file_path.suffix not in supported_extensions:
            continue

        results["total_files"] += 1

        try:
            if file_path.suffix == ".py":
                source = file_path.read_text(encoding="utf-8")
                compile(source, str(file_path), "exec")

            elif file_path.suffix == ".js":
                result = subprocess.run(
                    ["node", "--check", str(file_path)],
                    capture_output=True,
                    text=True,
                    timeout=10
                )

                if result.returncode != 0:
                    raise SyntaxError(result.stderr.strip())

            results["passed"].append(str(file_path))

        except Exception as error:
            results["failed"].append({
                "file": str(file_path),
                "error": str(error),
            })

    return results


def validate_javascript(project_dir):
    return validate_project_code(project_dir)
