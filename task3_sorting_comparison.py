import random
import timeit


def insertion_sort(arr: list) -> list:
    # Сортування вставками, складність O(n^2)
    result = arr[:]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(arr: list) -> list:
    # Сортування злиттям, складність O(n log n)
    if len(arr) <= 1:
        return arr[:]
    middle = len(arr) // 2
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])
    return merge(left, right)


def merge(left: list, right: list) -> list:
    # Злиття двох відсортованих списків
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def timsort(arr: list) -> list:
    # Вбудований у Python алгоритм (Timsort)
    return sorted(arr)


def measure(func, data: list, number: int = 5) -> float:
    # Замір середнього часу виконання через timeit
    return timeit.timeit(lambda: func(data), number=number) / number


def make_datasets(size: int) -> dict:
    # Різні набори даних для чесного порівняння
    random_data = [random.randint(0, size) for _ in range(size)]
    return {
        "випадковий": random_data,
        "відсортований": sorted(random_data),
        "зворотний": sorted(random_data, reverse=True),
    }


def main() -> None:
    sizes = [100, 1000, 5000, 10000]
    algorithms = {
        "Insertion": insertion_sort,
        "Merge": merge_sort,
        "Timsort": timsort,
    }

    for size in sizes:
        print(f"\n=== Розмір масиву: {size} ===")
        datasets = make_datasets(size)
        for data_name, data in datasets.items():
            print(f"\n  Набір даних: {data_name}")
            for algo_name, algo in algorithms.items():
                # На великих масивах вставки надто повільні — пропускаємо
                if algo_name == "Insertion" and size > 5000:
                    print(f"    {algo_name:<10}: пропущено (надто повільно)")
                    continue
                elapsed = measure(algo, data)
                print(f"    {algo_name:<10}: {elapsed:.6f} с")


if __name__ == "__main__":
    main()
