
from pathlib import Path
from backend.tools.code_generator import write_generated_files

sample = """
FILE: backend/server.js
```javascript
const express = require("express");
const app = express();

app.listen(3000);
```

FILE: backend/config.js
```javascript
module.exports = {};
```
"""

output_dir = Path("projects/generated_project/extraction_test")

created_files = write_generated_files(sample, output_dir)

print("\n--- GENERATED FILES ---")

for file_path in created_files:
    print(file_path)
    print(file_path.read_text(encoding="utf-8"))

    assert "```" not in file_path.read_text(encoding="utf-8")

print("\nFile generation test passed!")
