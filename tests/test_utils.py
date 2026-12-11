from src.utils import to_int, to_str


def test_to_str():
    assert to_str([1, 2, 3]) == ["1", "2", "3"]


def test_to_int():
    assert to_int(["1", "2", "3"]) == [1, 2, 3]
