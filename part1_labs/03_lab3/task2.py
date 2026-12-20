from collections import deque


def add_passenger(priority, normal, name, age):
    # 65 yaşdan yuxarı sərnişinlər prioritet növbəyə daxil olur.
    if age > 65:
        priority.append((name, age))
    else:
        normal.append((name, age))


def board_passenger(priority, normal):
    # Əvvəl prioritet növbə, sonra normal növbə yoxlanılır.
    if priority:
        passenger = priority.popleft()
    elif normal:
        passenger = normal.popleft()
    else:
        print("Növbə boşdur.")
        return None
    print(f"Avtobusa mindi: {passenger[0]} - {passenger[1]} yaş")
    return passenger


def show_queue(priority, normal):
    print("Avtobus növbəsi (minmə sırası):")
    if not priority and not normal:
        print("Növbə boşdur.")
    for name, age in priority:
        print(f"{name} - {age} yaş (prioritet)")
    for name, age in normal:
        print(f"{name} - {age} yaş (normal)")


if __name__ == "__main__":
    priority = deque()
    normal = deque()
    add_passenger(priority, normal, "Murad", 20)
    add_passenger(priority, normal, "Əhməd", 70)
    add_passenger(priority, normal, "Nigar", 65)
    add_passenger(priority, normal, "Fatma", 66)
    show_queue(priority, normal)
    for _ in range(5):
        board_passenger(priority, normal)
