def parse_size(size_str: str) -> int:
    size_str = size_str.strip().upper()

    if size_str.endswith("GB"):
        return int(float(size_str[:-2]) * 1024 * 1024 * 1024)
    elif size_str.endswith("MB"):
        return int(float(size_str[:-2]) * 1024 * 1024)
    else:
        raise ValueError("Use MB or GB (e.g. 500MB, 2GB)")
