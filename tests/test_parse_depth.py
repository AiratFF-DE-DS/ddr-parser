import pytest

from ddr_parser.parse_depth_m import parse_depth_m

VALID = [("2000.0 m", 2000.0), ("3000 ft", 914.4), ("3,000 ft", 914.4)]
INVALID = ["ft", ".5 m", "", "m", "2438", "-50 m"]


@pytest.mark.parametrize("text, expected", VALID)
def test_valid(text, expected):
    assert parse_depth_m(text) == pytest.approx(expected)


@pytest.mark.parametrize("text", INVALID)
def test_invalid(text):
    with pytest.raises(ValueError):
        parse_depth_m(text)


# def test_parse_depth_m():
#    assert parse_depth_m("2000 m") == 2000.0

# def test_parse_depth_ft():
#    assert parse_depth_m("3000 ft") == pytest.approx(914.4)

# def test_parse_depth_ft_comma():
#    assert parse_depth_m("3,000 ft") == pytest.approx(914.4)

# def test_no_value():
#    with pytest.raises(ValueError):
#        parse_depth_m("")
