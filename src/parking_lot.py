import math
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from src.models import Car, ParkingSpot


class ParkingLot:
    """
    智慧停車場核心管理系統
    使用 Hash Table (Python dict) 實現 O(1) 車牌查詢、停車格分配與費率查找。
    """

    # 費率表（元/小時）— 使用 dict 實現 O(1) 費率查找
    HOURLY_RATES: Dict[str, int] = {
        "car": 40,
        "motorcycle": 20,
        "ev": 50,
    }

    def __init__(self, name: str, car_spots: int = 10, moto_spots: int = 5, ev_spots: int = 3):
        self.name = name
        # 以 spot_id 為 key 的停車格雜湊表
        self.spots: Dict[str, ParkingSpot] = {}
        # 以車牌 plate 為 key 的在場車輛雜湊表 (O(1) 查詢)
        self.active_cars: Dict[str, Car] = {}
        # 歷史出場紀錄
        self.history: List[Dict] = []

        self._init_spots("C", car_spots, "car")
        self._init_spots("M", moto_spots, "motorcycle")
        self._init_spots("E", ev_spots, "ev")

    def _init_spots(self, prefix: str, count: int, spot_type: str) -> None:
        for i in range(1, count + 1):
            spot_id = f"{prefix}{i:02d}"
            self.spots[spot_id] = ParkingSpot(spot_id, spot_type)

    def find_available_spot(self, vehicle_type: str) -> Optional[ParkingSpot]:
        """尋找符合車種的第一個空車位"""
        for spot in self.spots.values():
            if not spot.occupied and spot.spot_type == vehicle_type:
                return spot
        return None

    def park_car(self, plate: str, vehicle_type: str = "car", entry_time: Optional[datetime] = None) -> Tuple[bool, str]:
        """車輛入場"""
        plate = plate.upper().strip()
        if not plate:
            return False, "車牌號碼不可為空。"
        if vehicle_type not in self.HOURLY_RATES:
            return False, f"不支援的車種：{vehicle_type}（支援 car / motorcycle / ev）。"
        if plate in self.active_cars:
            return False, f"車輛 {plate} 已在場內，停放於車格 {self.active_cars[plate].spot_id}。"

        spot = self.find_available_spot(vehicle_type)
        if not spot:
            return False, f"目前沒有可用的 {vehicle_type} 停車格。"

        car = Car(plate, vehicle_type)
        car.park(spot.spot_id, entry_time=entry_time)
        spot.assign_car(car)
        self.active_cars[plate] = car

        return True, f"入場成功！車牌 {plate} 已停放至車格 {spot.spot_id}。"

    def exit_car(self, plate: str, exit_time: Optional[datetime] = None) -> Tuple[bool, str, int]:
        """車輛出場並計算停車費"""
        plate = plate.upper().strip()
        car = self.active_cars.get(plate)
        if not car or not car.spot_id or not car.entry_time:
            return False, f"查無在場車輛：{plate}。", 0

        now = exit_time or datetime.now()
        duration_seconds = max((now - car.entry_time).total_seconds(), 0)
        # 未滿一小時以一小時計，至少 1 小時
        hours = max(1, math.ceil(duration_seconds / 3600))
        rate = self.HOURLY_RATES[car.vehicle_type]
        fee = hours * rate

        spot_id = car.spot_id
        self.spots[spot_id].release_car()
        del self.active_cars[plate]

        record = {
            "plate": plate,
            "vehicle_type": car.vehicle_type,
            "spot_id": spot_id,
            "entry_time": car.entry_time.strftime("%Y-%m-%d %H:%M:%S"),
            "exit_time": now.strftime("%Y-%m-%d %H:%M:%S"),
            "hours": hours,
            "fee": fee,
        }
        self.history.append(record)

        msg = (
            f"出場成功！車牌：{plate} | 車格：{spot_id} | "
            f"停車時數：{hours} 小時 | 應繳費用：NT$ {fee}"
        )
        return True, msg, fee

    def find_car(self, plate: str) -> Optional[Car]:
        """使用 dict 進行 O(1) 車牌查詢"""
        return self.active_cars.get(plate.upper().strip())

    def get_status(self) -> Dict[str, Dict[str, int]]:
        """取得各車種停車格使用狀態"""
        summary: Dict[str, Dict[str, int]] = {
            "car": {"total": 0, "occupied": 0, "available": 0},
            "motorcycle": {"total": 0, "occupied": 0, "available": 0},
            "ev": {"total": 0, "occupied": 0, "available": 0},
        }
        for spot in self.spots.values():
            st = spot.spot_type
            summary[st]["total"] += 1
            if spot.occupied:
                summary[st]["occupied"] += 1
            else:
                summary[st]["available"] += 1
        return summary
```[cite: 6]
