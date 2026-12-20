from collections import deque


def add_customer(queue, name, medicine):
    # Yeni müştəri növbənin sonuna əlavə olunur.
    queue.append((name, medicine))


def serve_customer(queue):
    # İlk gələn müştəri birinci xidmət alır (FIFO).
    if not queue:
        print("Növbə boşdur.")
        return None
    customer = queue.popleft()
    print(f"Xidmət göstərildi: {customer[0]} - {customer[1]}")
    return customer


def show_queue(queue):
    print("Aptek növbəsi:")
    if not queue:
        print("Növbə boşdur.")
    for name, medicine in queue:
        print(f"{name} - {medicine}")


if __name__ == "__main__":
    queue = deque()
    add_customer(queue, "Aysel", "Vitamin C")
    add_customer(queue, "Murad", "Parasetamol")
    add_customer(queue, "Nigar", "Maqnezium")
    show_queue(queue)
    serve_customer(queue)
    show_queue(queue)
