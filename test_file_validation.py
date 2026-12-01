from pathlib import Path

from backend.tools.debugging_tool import validate_corrected_file


def test_file_validation():

    test_dir = Path(
        "projects/generated_project/debug_validation_test"
    )

    test_dir.mkdir(parents=True, exist_ok=True)

    # Test 1: Valid JavaScript
    valid_file = test_dir / "valid.js"

    valid_file.write_text(
        "function greet(name) {\n"
        "    return 'Hello ' + name;\n"
        "}\n",
        encoding="utf-8"
    )

    valid, message = validate_corrected_file(valid_file)

    print("\nValid JavaScript:")
    print("Result:", valid)
    print("Message:", message)

    # Test 2: Invalid JavaScript
    invalid_file = test_dir / "invalid.js"

    invalid_file.write_text(
        "function greet( {\n"
        "    return 'Hello';\n"
        "}\n",
        encoding="utf-8"
    )

    valid, message = validate_corrected_file(invalid_file)

    print("\nInvalid JavaScript:")
    print("Result:", valid)
    print("Message:", message)


if __name__ == "__main__":
    test_file_validation()