import random


def generate_file_sizes(total_bytes: int):
    sizes = []
    remaining = total_bytes

    while remaining > 0:
        chunk = random.randint(int(total_bytes * 0.02), int(total_bytes * 0.08))
        chunk = min(chunk, remaining)

        sizes.append(chunk)
        remaining -= chunk

    return sizes
