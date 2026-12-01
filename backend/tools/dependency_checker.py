
import json
import re
from pathlib import Path


def check_dependencies(project_dir):
    """
    Check whether external JavaScript packages imported
    by source files are declared in package.json.
    """

    project_dir = Path(project_dir).resolve()

    package_file = project_dir / "package.json"

    if not package_file.exists():
        raise FileNotFoundError(
            f"package.json not found in {project_dir}"
        )

    package_data = json.loads(
        package_file.read_text(encoding="utf-8")
    )

    declared_dependencies = set(
        package_data.get("dependencies", {}).keys()
    )

    declared_dependencies.update(
        package_data.get("devDependencies", {}).keys()
    )

    # Built-in Node.js modules that don't need installation.
    builtin_modules = {
        "assert", "buffer", "child_process", "crypto",
        "events", "fs", "http", "https", "os", "path",
        "process", "stream", "url", "util", "zlib",
        "node:assert", "node:buffer", "node:child_process",
        "node:crypto", "node:events", "node:fs",
        "node:http", "node:https", "node:os", "node:path",
        "node:process", "node:stream", "node:url",
        "node:util", "node:zlib",
    }

    imported_packages = set()

    js_files = list(project_dir.rglob("*.js"))

    for file_path in js_files:
        content = file_path.read_text(
            encoding="utf-8",
            errors="replace",
        )

        # CommonJS imports: require("express")
        commonjs_imports = re.findall(
            r"""require\(\s*["']([^"']+)["']\s*\)""",
            content,
        )

        # ES module imports: import ... from "express"
        es_imports = re.findall(
            r"""from\s+["']([^"']+)["']""",
            content,
        )

        for module in commonjs_imports + es_imports:
            # Ignore relative and absolute local imports.
            if module.startswith((".", "/")):
                continue

            # Extract package name from scoped or normal imports.
            parts = module.split("/")

            if module.startswith("@") and len(parts) >= 2:
                package_name = "/".join(parts[:2])
            else:
                package_name = parts[0]

            if package_name not in builtin_modules:
                imported_packages.add(package_name)

    missing_dependencies = sorted(
        imported_packages - declared_dependencies
    )

    return {
        "total_imports": len(imported_packages),
        "declared_dependencies": sorted(declared_dependencies),
        "missing_dependencies": missing_dependencies,
        "status": (
            "PASS"
            if not missing_dependencies
            else "FAIL"
        ),
    }
