"""Write one bathroom-mirror note (123 characters) to /output/entry.txt."""

import os
from pathlib import Path

NOTE = (
"The cat drank from your water glass at 3 a.m. I said nothing "
"because you looked so peaceful. Fresh glass by the sink, love."
)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")
print(NOTE)
