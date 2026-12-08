def chunks(items, size):
    return [items[i:i + size] for i in range(0, len(items) - size + 1, size)]


if __name__ == "__main__":
    print(chunks([1, 2, 3, 4, 5], 2))
