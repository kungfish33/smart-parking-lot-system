import unittest
from datetime import datetime, timedelta
from src.parking_lot import ParkingLot


class TestParkingLot(unittest.TestCase):
    def setUp(self):
        self.lot = ParkingLot("Test Lot", car_spots=2, moto_spots=1, ev_spots=1)

    def test_park_and_find_car(self):
        ok, msg = self.lot.park_car("abc-1234", "car")
        self.assertTrue(ok)
        car = self.lot.find_car("ABC-1234")
        self.assertIsNotNone(car)
        self.assertEqual(car.spot_id, "C01")

    def test_duplicate_plate(self):
        self.lot.park_car("ABC-1234", "car")
        ok, _ = self.lot.park_car("ABC-1234", "car")
        self.assertFalse(ok)

    def test_exit_fee_calculation(self):
        entry = datetime(2026, 12, 30, 10, 0, 0)
        exit_t = entry + timedelta(hours=2, minutes=15)  # 應進位為 3 小時
        self.lot.park_car("XYZ-9999", "car", entry_time=entry)
        ok, _, fee = self.lot.exit_car("XYZ-9999", exit_time=exit_t)
        self.assertTrue(ok)
        self.assertEqual(fee, 3 * 40)
        self.assertIsNone(self.lot.find_car("XYZ-9999"))

    def test_full_capacity(self):
        self.assertTrue(self.lot.park_car("MOTO-1", "motorcycle")[0])
        self.assertFalse(self.lot.park_car("MOTO-2", "motorcycle")[0])


if __name__ == "__main__":
    unittest.main()
