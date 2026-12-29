from datetime import datetime

bookings = []
next_booking_id = 1


def create_booking(resource, date, time):
    """Создаёт новое бронирование ресурса."""
    global next_booking_id

    if not isinstance(resource, str) or not resource.strip():
        raise ValueError("Resource name cannot be empty.")

    if not isinstance(date, str) or not date.strip():
        raise ValueError("Booking date cannot be empty.")

    if not isinstance(time, str) or not time.strip():
        raise ValueError("Booking time cannot be empty.")

    resource = resource.strip()
    date = date.strip()
    time = time.strip()

    try:
        booking_datetime = datetime.strptime(
            f"{date} {time}", "%Y-%m-%d %H:%M"
        )
    except ValueError:
        raise ValueError("Invalid date or time format.")

    if booking_datetime <= datetime.now():
        raise ValueError("Booking date must be in the future.")

    if not check_availability(resource, date):
        raise ValueError("Resource is already booked for this date.")

    booking = {
        "id": next_booking_id,
        "resource": resource,
        "date": date,
        "time": time,
        "status": "active"
    }

    bookings.append(booking)
    next_booking_id += 1

    return booking


def list_bookings(resource):
    """Возвращает активные бронирования ресурса."""
    return [
        booking for booking in bookings
        if booking["resource"] == resource
        and booking["status"] == "active"
    ]


def cancel_booking(booking_id):
    """Отменяет бронирование по его идентификатору."""
    for booking in bookings:
        if booking["id"] == booking_id:
            if booking["status"] == "cancelled":
                return False

            booking["status"] = "cancelled"
            return True

    return False


def check_availability(resource, date):
    """Проверяет доступность ресурса на указанную дату."""
    return not any(
        booking["resource"] == resource
        and booking["date"] == date
        and booking["status"] == "active"
        for booking in bookings
    )


def get_booking_stats():
    """Возвращает статистику бронирований."""
    total = len(bookings)
    active = sum(
        1 for booking in bookings
        if booking["status"] == "active"
    )
    cancelled = sum(
        1 for booking in bookings
        if booking["status"] == "cancelled"
    )

    return {
        "total": total,
        "active": active,
        "cancelled": cancelled
    }
