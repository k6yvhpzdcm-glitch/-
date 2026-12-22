import random
import time

random.seed(42)                      # фиксированный seed — данные одинаковые у всех
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
    "A_random":       BASE,                                   # случайные
    "B_sorted":       sorted(BASE),                           # отсортированы по возрастанию
    "C_reverse":      sorted(BASE, reverse=True),             # отсортированы по убыванию
    "D_nearly":       None,                                   # почти отсортированные (см. ниже)
    "E_dups":         [random.randint(0, 49) for _ in range(5000)],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE)
for _ in range(50):
    i = random.randint(0, len(D) - 2)
    D[i], D[i + 1] = D[i + 1], D[i]
DATA["D_nearly"] = D

def bubble_sort(a): # a - некий список, далее используем а.copy чтобы работать с копией и не менять исходный список
    result = a.copy()  # Создал копию, чтобы сохранить исходный набор для других вариантов сортировки
    cmp_count = 0
    swap_count = 0

    for end in range(len(result) - 1, 0, -1): # len(result) вернет длину списка, а цикл пройдет с шагом -1 (-1 чтобы перевести элемент на индекс)
        for i in range(end):
            cmp_count += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swap_count += 1
    return result, cmp_count, swap_count # вернет нам (сорт список, колво сравнений и колво обменов)

def bubble_sort_early(a):
    result = a.copy()
    cmp_count = 0
    swap_count = 0

    for end in range(len(result) - 1, 0, -1):
        changed = False # Сбрасываем флаг свапа перед каждым проходом. Изначально он у нас задан в вводных данных
        for i in range(end):
            cmp_count += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swap_count += 1
                changed = True

        if not changed: # Если обменов не было, список уже отсортирован
            break

    return result, cmp_count,swap_count

def bubble_sort_last(a):
    result = a.copy()
    cmp_count = 0
    swap_count = 0
    end = len(result) - 1

    while end > 0:
        last_swaplast = 0

        for i in range(end):
            cmp_count += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swap_count += 1
                last_swap= i # Запоминаем индекс левого элемента обменённой пары

        # Следующий проход проверяет пары с левым индексом меньше last_swap
        # Если last_swap равен 0, проверять больше нечего

        end = last_swap

    return result, cmp_count, swap_count

def main():
    n = len(BASE)
    expected = n * (n - 1) // 2

    print("Ожидаемое число сравнений обычной сортировки:", expected)

    versions = {
        "Обычная": bubble_sort,
        "Ранний выход": bubble_sort_early,
        "Граница последнего обмена": bubble_sort_last
    }

    for name, values in DATA.items():
        print("\nНабор:", name)
        correct = sorted(values)

        for version_name, sort_function in versions.items():
            start = time.perf_counter()
            result, cmp_count, swap_count = sort_function(values)
            seconds = time.perf_counter() - start

            print(
                version_name,
                "| Правильно:", result == correct,
                "| Сравнения:", cmp_count,
                "| Обмены:", swap_count,
                "| Время:", round(seconds, 6), "сек."
            )


if __name__ == "__main__":
    main()
