from app.art import make_svg


def test_same_seed_same_art():
    assert make_svg("v1.0") == make_svg("v1.0")


def test_different_seed_different_art():
    assert make_svg("v1.0") != make_svg("v2.0")
