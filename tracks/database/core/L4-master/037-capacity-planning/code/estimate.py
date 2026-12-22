# module: back-of-envelope sizing. Every function takes assumptions and returns one number.
SECONDS_PER_DAY = 86_400
GB = 1_000_000_000


def average_per_second(events_per_day):
    return events_per_day / SECONDS_PER_DAY


def peak_per_second(events_per_day, peak_factor):
    return average_per_second(events_per_day) * peak_factor


def table_bytes(rows, bytes_per_row, fill=0.7):
    """`fill` is how full the pages are on average."""
    return rows * bytes_per_row / fill


def index_bytes(rows, key_bytes, pointer_bytes=8, fill=0.7):
    return rows * (key_bytes + pointer_bytes) / fill


def connections_needed(queries_per_second, seconds_per_query):
    """Little's law: work in progress = arrival rate x time per item."""
    return queries_per_second * seconds_per_query
