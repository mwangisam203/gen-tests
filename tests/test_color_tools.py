

from learning_lab.color_tools import hex_to_rgb, rgb_to_hex


def test_rgb_to_hex_formats_lowercase_hex():
    assert rgb_to_hex(255, 165, 0) == "#ffa500"




def test_hex_to_rgb_parses_color():
    assert hex_to_rgb("#ffa500") == (255, 165, 0)
