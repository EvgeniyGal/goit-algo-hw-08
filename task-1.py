import heapq


def min_cost_to_connect_cables(cable_lengths: list[int]) -> int:
    """
    Знаходить мінімальні загальні витрати на об'єднання всіх кабелів.

    Витрати на об'єднання двох кабелів дорівнюють їхній сумі довжин.

    Args:
        cable_lengths: Список початкових довжин кабелів.

    Returns:
        Мінімальні загальні витрати.
    """
    # 1. Ініціалізуємо мінімальну купу з початковими довжинами кабелів.
    # heapq.heapify перетворює список на купу 'in-place'.
    heapq.heapify(cable_lengths)

    total_cost = 0

    # 2. Продовжуємо об'єднання, доки в купі не залишиться один кабель.
    while len(cable_lengths) > 1:
        # 3. Вилучаємо два найкоротші кабелі з купи.
        # heapq.heappop вилучає та повертає найменший елемент (корінь купи).
        shortest1 = heapq.heappop(cable_lengths)
        shortest2 = heapq.heappop(cable_lengths)

        # 4. Обчислюємо вартість об'єднання (суму довжин).
        connection_cost = shortest1 + shortest2

        # 5. Додаємо цю вартість до загальних витрат.
        total_cost += connection_cost

        # 6. Додаємо новий об'єднаний кабель назад у купу.
        # heapq.heappush вставляє елемент, підтримуючи властивість купи.
        heapq.heappush(cable_lengths, connection_cost)

    return total_cost


# --- Приклад Використання ---
cables = [4, 3, 2, 6, 12, 5, 7, 11]
min_cost = min_cost_to_connect_cables(
    cables.copy()
)  # Використовуємо копію, бо функція змінює список
print(f"Початкові довжини кабелів: {cables}")
print(f"Мінімальні загальні витрати на об'єднання: {min_cost}")

# Приклад 2
cables_2 = [8, 4, 6, 12, 3, 2, 6, 12]
min_cost_2 = min_cost_to_connect_cables(cables_2.copy())
print(f"Початкові довжини кабелів: {cables_2}")
print(f"Мінімальні загальні витрати на об'єднання: {min_cost_2}")
