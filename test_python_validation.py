from pathlib import Path
from backend.tools.test_runner import validate_project_code

results = validate_project_code(Path("."))

print("\n--- VALIDATION RESULTS ---")
print("Total files:", results["total_files"])
print("Passed:", len(results["passed"]))
print("Failed:", len(results["failed"]))

for error in results["failed"]:
    print("\nFile:", error["file"])
    print("Error:", error["error"])