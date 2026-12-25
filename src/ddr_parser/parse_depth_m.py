import re


def parse_depth_m(text: str) -> float:

    text = text.lower()

    if text == "":
        raise ValueError("No text data is provided")

    text = text.strip()
    text = text.lower()

    DEPTH_RE = re.compile(r"^(?P<value>\d+(?:,\d{3})*(?:\.\d+)?)\s*(?P<unit>m|ft)$")
    match = DEPTH_RE.fullmatch(text)

    if not match:
        raise ValueError("The argument does not have units or wrong number format")

    depth = match.group(1)
    depth = depth.replace(",", "")
    depth = float(depth)
    unit = match.group(2)

    if unit == "ft":
        depth = depth * 0.3048

    print(depth)

    return depth
