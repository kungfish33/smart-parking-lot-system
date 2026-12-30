from datetime import datetime
from typing import Optional


class Car:
    """代表單一車輛的資料模型"""

    def __init__(self, plate: str, vehicle_type: str = "car"):
        self.plate = plate.upper().strip()
        self.vehicle_type = vehicle_type  # "car", "motorcycle", "ev"
        self.entry_time: Optional[datetime] = None
        self.spot_id: Optional[str] = None

    def park(self, spot_id: str, entry_time: Optional[datetime] = None) -> None:
        self.spot_id = spot_id
        self.entry_time = entry_time or datetime.now()

    def leave(self) -> Optional[datetime]:
        return datetime.now()

    def __repr__(self) -> str:
        return f"Car(plate='{self.plate}', type='{self.vehicle_type}', spot='{self.spot_id}')"


class ParkingSpot:
    """代表單一停車格"""

    def __init__(self, spot_id: str, spot_type: str = "car"):
        self.spot_id = spot_id
        self.spot_type = spot_type
        self.occupied: bool = False
        self.car: Optional[Car] = None

    def assign_car(self, car: Car) -> bool:
        if self.occupied:
            return False
        self.car = car
        self.occupied = True
        return True

    def release_car(self) -> Optional[Car]:
        if not self.occupied:
            return None
        car = self.car
        self.car = None
        self.occupied = False
        return car

    def __repr__(self) -> str:
        status = f"占用中({self.car.plate})" if self.occupied and self.car else "空位"
        return f"[{self.spot_id} | {self.spot_type}] {status}"