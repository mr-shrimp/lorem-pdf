def estimate(total_bytes: int, file_count: int):
    total_bytes = int(total_bytes)
    file_count = int(file_count)

    avg = total_bytes // file_count

    return {"avg": int(avg), "min": int(avg * 0.7), "max": int(avg * 1.3)}
