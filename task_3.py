import heapq


def min_cost_connect_cables(cables):
    """
    Знаходить мінімальні витрати на з'єднання всіх кабелів.
    Використовує мінімальну купу (min-heap):
    на кожному кроці об'єднуємо два найкоротших кабелі.
    """
    if len(cables) == 1:
        return 0

    # Будуємо мінімальну купу з довжин кабелів
    heap = cables[:]
    heapq.heapify(heap)

    total_cost = 0

    while len(heap) > 1:
        # Витягуємо два найкоротших кабелі
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        # Вартість з'єднання — сума їхніх довжин
        cost = first + second
        total_cost += cost

        # Отриманий кабель повертаємо в купу
        heapq.heappush(heap, cost)

    return total_cost


# Перевірка
cables = [4, 3, 2, 6]
result = min_cost_connect_cables(cables)
print(f"Кабелі: {cables}")
print(f"Мінімальні загальні витрати: {result}")

# Ще один приклад
cables2 = [1, 2, 3, 4, 5]
result2 = min_cost_connect_cables(cables2)
print(f"\nКабелі: {cables2}")
print(f"Мінімальні загальні витрати: {result2}")
