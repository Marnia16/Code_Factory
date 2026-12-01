
from pathlib import Path

from backend.tools.testing_engine import run_debugging_loop

test_dir = Path(
    "projects/generated_project/python_debug_test"
)

test_dir.mkdir(parents=True, exist_ok=True)

broken_file = test_dir / "broken_test.py"

broken_file.write_text(
    "def greet(name):\n"
    "print('Hello', name)\n\n"
    "greet('Code Factory')\n",
    encoding="utf-8"
)

print("Testing automatic Python debugging...")

results = run_debugging_loop(
    test_dir,
    max_attempts=2
)

print("\n--- DEBUGGING RESULTS ---")
print(results)
