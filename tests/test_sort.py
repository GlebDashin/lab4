from src.benchmark import generate_data
from src.sorts import merge_sort, selection_sort


def test_selection_sort():
    test_cases = [
        [],
        [5],
        [1, 2, 3],
        [3, 2, 1],
        [3, 1, 3, 2],
        [-3, 2, -1, 0],
        [5, 2, 4, 1, 3],
        generate_data(100, "random"),
        generate_data(500, "random"),
    ]

    for arr in test_cases:
        original = arr.copy()
        assert selection_sort(arr) == sorted(original)
        assert arr == original


def test_merge_sort():
    test_cases = [
        [],
        [5],
        [1, 2, 3],
        [3, 2, 1],
        [3, 1, 3, 2],
        [-3, 2, -1, 0],
        [5, 2, 4, 1, 3],
        generate_data(100, "random"),
        generate_data(500, "random"),
    ]

    for arr in test_cases:
            original = arr.copy()
            assert merge_sort(arr) == sorted(original)
            assert arr == original