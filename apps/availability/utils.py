from datetime import datetime, timedelta


def generate_slots(start_time, end_time, interval_minutes=30):
    slots = []
    current = datetime.combine(
        datetime.today(), start_time
    )

    end = datetime.combine(
        datetime.today(), end_time
    )

    while current < end:
        slots.append(current.time())
        current += timedelta(minutes=interval_minutes)

    return slots
