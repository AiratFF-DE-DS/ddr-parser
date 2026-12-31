from pathlib import Path
from pypdf import PdfReader

DDRS_LIST_FILE = "reports.txt"


def load_ddr_list(reports_path: Path) -> list[str]:

    with open(reports_path) as f:
        output_list = f.readlines()

    output_list = [path.strip("\n") for path in output_list]

    return output_list


def load_report_text(path: Path, mode="plain") -> str:

    output = ""

    if not Path.exists(path):
        raise(FileNotFoundError("File does not exist or path is wrong"))

    pdf_reader = PdfReader(path)
    
    try:
        for page in pdf_reader.pages:
            output += page.extract_text(extraction_mode=mode)+r"\n"
    except ValueError as err:
        raise(ValueError("Error in reading the file")) from err

    if output == "":
        raise(ValueError("Cannot read the file")) 

    return output

