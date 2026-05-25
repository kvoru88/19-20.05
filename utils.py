from datetime import timedelta


def format_bytes(n):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if n < 1024:
            return f"{n:.2f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024


def format_uptime(seconds):
    return str(timedelta(seconds=int(seconds)))


def progress_bar(percent, width=20):
    filled = int(width * percent / 100)

    return (
        "[" +
        "#" * filled +
        "-" * (width - filled) +
        f"] {percent:.1f}%"
    )


def print_table(headers, rows):
    widths = [len(str(h)) for h in headers]

    for row in rows:
        for i, col in enumerate(row):
            widths[i] = max(
                widths[i],
                len(str(col))
            )

    header = " | ".join(
        str(headers[i]).ljust(widths[i])
        for i in range(len(headers))
    )

    print(header)
    print("-" * len(header))

    for row in rows:
        print(
            " | ".join(
                str(row[i]).ljust(widths[i])
                for i in range(len(row))
            )
        )


def confirm(prompt):
    while True:
        ans = input(
            f"{prompt} (y/n): "
        ).lower()

        if ans == "y":
            return True

        if ans == "n":
            return False

        print("Введите y или n")
