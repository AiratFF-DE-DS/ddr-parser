import os
from pathlib import Path

ddr_path = Path(
    r"C:\Volve\WellData\Daily Drilling report - PDF Version"
    r"\Daily Drilling report - PDF Version"
)
reports_path = Path(
    r"C:\VS Code Projects"
    r"\AI Agent Engineering Course\ddr-parser\scripts"
)
reports_file = "reports.txt"

for _dirs, _paths, files in os.walk(ddr_path):
    with open(reports_path / reports_file, "w") as f:
        for file in files:
            if "F_11_T2" in file:
                f.write(str(ddr_path / file) + "\n")
