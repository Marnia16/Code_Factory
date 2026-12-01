
import re
import py_compile
import shutil
import subprocess

from pathlib import Path

from backend.agents.debugging_agent import DebuggingAgent


def extract_corrected_code(response: str) -> str:
    """
    Extract corrected code from a Markdown code block.
    """

    code_pattern = r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```"

    matches = re.findall(
        code_pattern,
        response,
        re.DOTALL
    )

    if not matches:
        raise ValueError("No corrected code found in response.")

    return matches[-1].strip()


def apply_code_fix(
    response: str,
    project_root: Path,
    file_path: str
) -> Path:
    """
    Back up the original file and apply the proposed correction.
    """

    project_root = Path(project_root).resolve()
    target_file = (project_root / file_path).resolve()

    if not target_file.is_relative_to(project_root):
        raise ValueError("Invalid file path.")

    corrected_code = extract_corrected_code(response)

    target_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Create a backup before modifying an existing file.
    if target_file.exists():
        backup_file = target_file.with_suffix(
            target_file.suffix + ".backup"
        )

        shutil.copy2(target_file, backup_file)

    # Apply the proposed correction.
    target_file.write_text(
        corrected_code + "\n",
        encoding="utf-8"
    )

    return target_file


def rollback_file(file_path: Path) -> bool:
    """
    Restore the original file from its backup.
    """

    file_path = Path(file_path).resolve()

    backup_file = file_path.with_suffix(
        file_path.suffix + ".backup"
    )

    if not backup_file.exists():
        raise FileNotFoundError("Backup file not found.")

    shutil.copy2(backup_file, file_path)

    return True


def validate_corrected_file(
    file_path: Path
) -> tuple[bool, str]:
    """
    Validate corrected Python or JavaScript files.
    """

    file_path = Path(file_path)

    if file_path.suffix == ".py":
        try:
            py_compile.compile(
                str(file_path),
                doraise=True
            )

            return True, "Python syntax validation passed."

        except py_compile.PyCompileError as error:
            return False, str(error)

    elif file_path.suffix == ".js":
        result = subprocess.run(
            ["node", "--check", str(file_path)],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            return True, "JavaScript syntax validation passed."

        return False, result.stderr.strip()

    return False, f"Unsupported file type: {file_path.suffix}"


def debug_and_fix(
    error_details: str,
    project_root: Path,
    file_path: str
) -> dict:
    """
    Analyze an error, apply the proposed correction,
    and validate the corrected file.
    """

    agent = DebuggingAgent()

    response = agent.run(error_details)

    # Check whether the agent returned a valid response.
    if not response:
        raise RuntimeError(
            "Debugging Agent returned an empty response."
        )

    # Apply the proposed correction.
    updated_file = apply_code_fix(
        response,
        project_root,
        file_path
    )

    # Validate the corrected file.
    is_valid, validation_message = validate_corrected_file(
        updated_file
    )

    if is_valid:
        status = "FIX_VALIDATED"

    else:
        status = "VALIDATION_FAILED"

        # Restore the original file if validation fails.
        backup_file = updated_file.with_suffix(
            updated_file.suffix + ".backup"
        )

        if backup_file.exists():
            rollback_file(updated_file)

    return {
        "agent_response": response,
        "updated_file": str(updated_file),
        "status": status,
        "validation_message": validation_message,
    }
