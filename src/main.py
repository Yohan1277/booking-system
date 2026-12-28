from datetime import datetime

from src import booking


def show_menu():
    """Выводит главное меню приложения."""
    print("\n===== BOOKING SYSTEM =====")
    print("1. Create booking")
    print("2. List bookings")
    print("3. Cancel booking")
    print("4. Check availability")
    print("5. Show booking statistics")
    print("0. Exit")


def create_booking_menu():
    """Запрашивает данные и создаёт бронирование."""
    resource = input("Enter resource name: ").strip()
    date = input("Enter date (YYYY-MM-DD): ").strip()
    time = input("Enter time (HH:MM): ").strip()

    try:
        result = booking.create_booking(resource, date, time)
        print(f"Booking created successfully. ID: {result['id']}")
    except ValueError as error:
        print(f"Error: {error}")


def list_bookings_menu():
    """Показывает бронирования выбранного ресурса."""
    resource = input("Enter resource name: ").strip()
    result = booking.list_bookings(resource)

    if not result:
        print("No active bookings found.")
        return

    print("\nActive bookings:")
    for item in result:
        print(
            f"ID: {item['id']} | "
            f"Resource: {item['resource']} | "
            f"Date: {item['date']} | "
            f"Time: {item['time']} | "
            f"Status: {item['status']}"
        )


def cancel_booking_menu():
    """Отменяет бронирование по идентификатору."""
    try:
        booking_id = int(input("Enter booking ID: "))
        if booking.cancel_booking(booking_id):
            print("Booking cancelled successfully.")
        else:
            print("Booking not found or already cancelled.")
    except ValueError:
        print("Error: booking ID must be an integer.")


def check_availability_menu():
    """Проверяет доступность ресурса."""
    resource = input("Enter resource name: ").strip()
    date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
        if booking.check_availability(resource, date):
            print("Resource is available.")
        else:
            print("Resource is already booked.")
    except ValueError:
        print("Error: invalid date format. Use YYYY-MM-DD.")


def show_statistics_menu():
    """Показывает статистику бронирований."""
    stats = booking.get_booking_stats()

    print("\nBooking statistics:")
    print(f"Total bookings: {stats['total']}")
    print(f"Active bookings: {stats['active']}")
    print(f"Cancelled bookings: {stats['cancelled']}")


def main():
    """Запускает основной цикл приложения."""
    while True:
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            create_booking_menu()
        elif choice == "2":
            list_bookings_menu()
        elif choice == "3":
            cancel_booking_menu()
        elif choice == "4":
            check_availability_menu()
        elif choice == "5":
            show_statistics_menu()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nApplication interrupted. Goodbye!")
