"""Parse five-field cron expressions into matcher sets."""

from dataclasses import dataclass

FIELDS = [
    ("minute", 0, 59),
    ("hour", 0, 23),
    ("day", 1, 31),
    ("month", 1, 12),
    ("weekday", 0, 6),
]


class CronParseError(Exception):
    pass


@dataclass(frozen=True)
class CronSpec:
    minutes: frozenset[int]
    hours: frozenset[int]
    days: frozenset[int]
    months: frozenset[int]
    weekdays: frozenset[int]


def _parse_field(expr: str, lo: int, hi: int, name: str) -> frozenset[int]:
    values: set[int] = set()
    for part in expr.split(","):
        step = 1
        if "/" in part:
            part, step_str = part.split("/", 1)
            if not step_str.isdigit() or int(step_str) == 0:
                raise CronParseError(f"{name}: bad step {step_str!r}")
            step = int(step_str)
        if part == "*":
            start, end = lo, hi
        elif "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
        else:
            start = end = int(part)
        if start < lo or end > hi or start > end:
            raise CronParseError(f"{name}: {part!r} out of range [{lo},{hi}]")
        values.update(range(start, end + 1, step))
    return frozenset(values)


def parse(expression: str) -> CronSpec:
    parts = expression.split()
    if len(parts) != 5:
        raise CronParseError(f"expected 5 fields, got {len(parts)}")
    sets = [
        _parse_field(raw, lo, hi, name)
        for raw, (name, lo, hi) in zip(parts, FIELDS)
    ]
    return CronSpec(*sets)
