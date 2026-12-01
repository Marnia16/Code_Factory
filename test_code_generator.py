
from pathlib import Path

from backend.tools.code_generator import write_generated_files


def test_code_generator():
    sample_code = """
FILE: app.py
```python
print("Hello Code Factory")
```

FILE: utils/helper.py
```python
def greet():
    return "Hello"
```
"""

    project_dir = Path("projects/generated_project/test_output")

    created_files = write_generated_files(
        sample_code,
        project_dir,
    )

    for file_path in created_files:
        print(f"Created: {file_path}")


if __name__ == "__main__":
    test_code_generator()
