"""Compute the next fire time for a parsed cron spec."""

from datetime import datetime, timedelta

from .parser import CronSpec


def matches(spec: CronSpec, at: datetime) -> bool:
    return (
        at.minute in spec.minutes
        and at.hour in spec.hours
        and at.day in spec.days
        and at.month in spec.months
        and at.weekday() in spec.weekdays
    )


def next_run(spec: CronSpec, after: datetime, limit_days: int = 366) -> datetime | None:
    candidate = after.replace(second=0, microsecond=0) + timedelta(minutes=1)
    horizon = after + timedelta(days=limit_days)
    while candidate <= horizon:
        if candidate.month not in spec.months:
            if candidate.month == 12:
                candidate = candidate.replace(year=candidate.year + 1, month=1, day=1, hour=0, minute=0)
            else:
                candidate = candidate.replace(month=candidate.month + 1, day=1, hour=0, minute=0)
            continue
        if candidate.day not in spec.days or candidate.weekday() not in spec.weekdays:
            candidate = (candidate + timedelta(days=1)).replace(hour=0, minute=0)
            continue
        if candidate.hour not in spec.hours:
            candidate = (candidate + timedelta(hours=1)).replace(minute=0)
            continue
        if candidate.minute not in spec.minutes:
            candidate += timedelta(minutes=1)
            continue
        return candidate
    return None
