from pathlib import Path

import pytest

from ddr_parser.loader import load_report_text

VOLVE_DIR = Path(r"C:\Volve\WellData")

VALID = [
    (
        Path(
            r"C:\Volve\WellData\Daily Drilling report - PDF Version"
            r"\Daily Drilling report - PDF Version\15_9_F_11_T2_2013_03_25.pdf"
        ),
        True,
    )
]
INVALID = [
    Path(
        r"C:\Volve\WellData\Daily Drilling report - PDF Version"
        r"\Daily Drilling report - PDF Version\15_9_F_11_T2_2013_03_25.pdd"
    )
]


@pytest.mark.parametrize("invalid_ddr_path", INVALID)
def test_invalid_path(invalid_ddr_path: Path):
    with pytest.raises(FileNotFoundError):
        load_report_text(invalid_ddr_path)


@pytest.mark.skipif(
    condition=not Path.exists(VOLVE_DIR), reason="Volve data not on this machine"
)
@pytest.mark.parametrize("ddr_path, expected", VALID)
def test_valid_text(ddr_path: Path, expected: bool):
    extracted_sample = load_report_text(ddr_path)
    assert ("15/9-F-11 T2" in extracted_sample) == expected
