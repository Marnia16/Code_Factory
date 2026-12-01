
from pathlib import Path
import re


def extract_generated_files(generated_code):
    """
    Extract file paths and source code from the
    Coding Agent's FILE: formatted response.
    """

    file_pattern = re.compile(
        r"(?m)^\s*(?:\*\*)?FILE:\s*([^\r\n*]+?)\s*(?:\*\*)?\s*$"
    )

    matches = list(file_pattern.finditer(generated_code))

    if not matches:
        raise ValueError(
            "No FILE: sections found in generated code."
        )

    generated_files = {}

    for index, match in enumerate(matches):
        file_path = match.group(1).strip()

        start = match.end()
        end = (
            matches[index + 1].start()
            if index + 1 < len(matches)
            else len(generated_code)
        )

        content = generated_code[start:end].strip()

        # Remove optional Markdown code fences.
        lines = content.splitlines()

        # Remove opening fence.
        if lines and re.match(
            r"^\s*```[a-zA-Z0-9_+-]*\s*$",
            lines[0]
        ):
            lines = lines[1:]

        # Remove closing fence.
        if lines and re.match(
            r"^\s*```\s*$",
            lines[-1]
        ):
            lines = lines[:-1]

        # Remove trailing Markdown separators.
        while lines and (
            not lines[-1].strip()
            or lines[-1].strip() == "---"
        ):
            lines.pop()

        content = "\n".join(lines).strip()

        if not content:
            raise ValueError(
                f"Empty content generated for: {file_path}"
            )

        generated_files[file_path] = content

    return generated_files


def write_generated_files(generated_code, project_dir):
    """
    Create generated source files safely inside
    the specified project directory.
    """

    project_dir = Path(project_dir).resolve()

    generated_files = extract_generated_files(
        generated_code
    )

    created_files = []

    for file_path, content in generated_files.items():
        relative_path = Path(file_path)

        # Reject absolute paths and parent traversal.
        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ValueError(
                f"Invalid generated file path: {file_path}"
            )

        output_path = (
            project_dir / relative_path
        ).resolve()

        if not output_path.is_relative_to(project_dir):
            raise ValueError(
                f"File path escapes project directory: {file_path}"
            )

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output_path.write_text(
            content + "\n",
            encoding="utf-8",
        )

        created_files.append(output_path)

    return created_files
