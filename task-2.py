import heapq
from typing import List


def merge_k_lists(lists: List[List[int]]) -> List[int]:
    """
    Об'єднує k відсортованих списків в один відсортований список за допомогою мінімальної купи.

    Args:
        lists: Список k відсортованих списків цілих чисел.

    Returns:
        Один об'єднаний відсортований список.
    """
    min_heap = []
    merged_list = []

    # 1. Ініціалізація купи: додаємо перший елемент з кожного списку.
    # Елемент купи: (значення, індекс_списку, індекс_елемента_в_списку)
    for i, current_list in enumerate(lists):
        if current_list:
            # i - індекс списку (потрібен для ідентифікації, звідки взяли елемент)
            # 0 - індекс елемента в списку (завжди 0 на старті)
            heapq.heappush(min_heap, (current_list[0], i, 0))

    # 2. Основний цикл об'єднання
    while min_heap:
        # Вилучаємо найменший елемент із купи
        value, list_index, element_index = heapq.heappop(min_heap)

        # Додаємо його до результуючого списку
        merged_list.append(value)

        # Перевіряємо, чи є наступний елемент у вихідному списку
        next_element_index = element_index + 1

        # list_index вказує, з якого списку ми взяли елемент
        current_list = lists[list_index]

        if next_element_index < len(current_list):
            # Додаємо наступний елемент з цього ж списку в купу
            next_value = current_list[next_element_index]
            heapq.heappush(min_heap, (next_value, list_index, next_element_index))

    return merged_list


# --- Приклад Використання ---
lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("\n--- Необов'язкове Завдання ---")
print(f"Вхідні списки: {lists}")
print(f"Відсортований список: {merged_list}")  # Очікується: [1, 1, 2, 3, 4, 4, 5, 6]

# Приклад 2
lists_2 = [[10, 20], [5, 15, 25], [30]]
merged_list_2 = merge_k_lists(lists_2)
print(f"Вхідні списки: {lists_2}")
print(f"Відсортований список: {merged_list_2}")
