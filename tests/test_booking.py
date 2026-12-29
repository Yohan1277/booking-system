
import unittest
from datetime import datetime, timedelta

from src import booking


class TestBookingSystem(unittest.TestCase):

    def setUp(self):
        booking.bookings.clear()
        booking.next_booking_id = 1

        self.future_date = (
            datetime.now() + timedelta(days=1)
        ).strftime("%Y-%m-%d")

    def test_create_booking(self):
        result = booking.create_booking(
            "Room A", self.future_date, "10:00"
        )

        self.assertEqual(result["id"], 1)
        self.assertEqual(result["resource"], "Room A")
        self.assertEqual(result["status"], "active")

    def test_list_bookings(self):
        booking.create_booking(
            "Room A", self.future_date, "10:00"
        )

        result = booking.list_bookings("Room A")

        self.assertEqual(len(result), 1)

    def test_cancel_booking(self):
        result = booking.create_booking(
            "Room A", self.future_date, "10:00"
        )

        cancelled = booking.cancel_booking(result["id"])

        self.assertTrue(cancelled)
        self.assertEqual(
            booking.bookings[0]["status"], "cancelled"
        )

    def test_check_availability(self):
        booking.create_booking(
            "Room A", self.future_date, "10:00"
        )

        self.assertFalse(
            booking.check_availability(
                "Room A", self.future_date
            )
        )

    def test_get_booking_stats(self):
        result = booking.create_booking(
            "Room A", self.future_date, "10:00"
        )
        booking.cancel_booking(result["id"])

        stats = booking.get_booking_stats()

        self.assertEqual(stats["total"], 1)
        self.assertEqual(stats["active"], 0)
        self.assertEqual(stats["cancelled"], 1)

    def test_create_booking_with_empty_resource(self):
        with self.assertRaises(ValueError):
            booking.create_booking(
                "", self.future_date, "10:00"
            )

    def test_create_booking_with_empty_date(self):
        with self.assertRaises(ValueError):
            booking.create_booking(
                "Room A", "", "10:00"
            )

    def test_create_booking_with_empty_time(self):
        with self.assertRaises(ValueError):
            booking.create_booking(
                "Room A", self.future_date, ""
            )

    def test_create_booking_with_invalid_date_format(self):
        with self.assertRaises(ValueError):
            booking.create_booking(
                "Room A", "invalid-date", "10:00"
            )


if __name__ == "__main__":
    unittest.main()
