import pytest

from src.benchmark import benchmark, generate_data
from src.sorts import merge_sort, selection_sort


def test_same_seed():
    first = generate_data(100, "random", 42)
    second = generate_data(100, "random", 42)

    assert first == second


def test_different_seed():
    first = generate_data(100, "random", 42)
    second = generate_data(100, "random", 43)

    assert first != second

def test_generate_data_size():
    result = generate_data(100, "random")

    assert len(result) == 100

def test_generate_data_random_range():
    result = generate_data(100, "random")

    assert all(-100 <= x <= 100 for x in result)

def test_generate_data_sorted():
    result = generate_data(10, "sorted")

    assert result == list(range(10))

def test_generate_data_reversed():
    result = generate_data(10, "reversed")

    assert result == list(range(10, 0, -1))

def test_generate_data_almost_sorted():
    result = generate_data(100, "almost_sorted")
    assert sorted(result) == list(range(100))

def test_generate_data_duplicates():
    result = generate_data(100, "duplicates")
    assert len(result) == 100
    assert len(set(result)) < len(result)

def test_generate_data_invalid_kind():
    with pytest.raises(ValueError):
        generate_data(100, "unknown")

def test_benchmark_returns_time():
    result = benchmark(selection_sort, [5, 2, 4, 1, 3])

    assert isinstance(result, float)
    assert result >= 0

def test_benchmark_calls_sort_function():
    calls = 0

    def fake_sort(arr):
        nonlocal calls
        calls += 1
        return arr

    benchmark(fake_sort, [3, 1, 2])

    assert calls == 5


def test_benchmark_empty_input():
    result = benchmark(merge_sort, [])

    assert result >= 0