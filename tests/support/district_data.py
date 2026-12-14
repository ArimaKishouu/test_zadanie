from secrets import randbelow
from time import time_ns


def district_name() -> str:
    return f"QA район {time_ns()} {randbelow(1_000_000)}"


def district_number() -> str:
    return str(100_000 + randbelow(900_000))
