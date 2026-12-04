import random
from time import perf_counter

from src.sorts import merge_sort, selection_sort


def generate_data(size: int, kind: str, seed: int = 42) -> list[int]:
    """Создание list с определнной последовательностью элементов"""
    rng = random.Random(seed)

    if kind == "random":
        result = []
        for _ in range(size):
            result.append(rng.randint(-size, size))
        return result

    if kind == "sorted":
        return list(range(size))

    if kind == "reversed":
        return list(range(size, 0, -1))

    if kind == "almost_sorted":
        arr = list(range(size))

        for _ in range(size // 20):
            i = rng.randrange(size)
            j = rng.randrange(size)
            arr[i], arr[j] = arr[j], arr[i]
        return arr

    if kind == "duplicates":
        return [rng.randint(0, 5) for _ in range(size)]

    raise ValueError("Неопределенный тип генерации")


def benchmark(sort_func, arr: list[int]) -> float:
    """Измерение времени работы сортировки"""
    total_time = 0

    for _ in range(5):
        data = arr.copy()

        start = perf_counter()
        sort_func(data)
        end = perf_counter()

        total_time += end - start

    return total_time / 5


def main() -> None:
    sizes = [100, 1000, 10000]

    kinds = [
        "random",
        "sorted",
        "reversed",
        "almost_sorted",
        "duplicates",
    ]

    with open("benchmark.csv", "w", encoding="utf-8") as file:
        file.write("Type,Size,Selection,Merge\n")

        for kind in kinds:
            for size in sizes:
                arr = generate_data(size, kind)

                selection_time = benchmark(selection_sort, arr)
                merge_time = benchmark(merge_sort, arr)

                file.write(
                    f"{kind},{size},{selection_time:.6f},{merge_time:.6f}\n"
                )


if __name__ == "__main__":
    main()