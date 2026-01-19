def parse_log(file_path):
    messages = []
    timestamps = []

    with open(file_path, "r") as f:
        for line in f:
            parts = line.strip().split()
            timestamps.append(parts[0])
            messages.append(parts[-1])

    return timestamps, messages
