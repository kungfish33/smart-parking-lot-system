from src.parking_lot import ParkingLot


def print_menu():
    print("\n" + "=" * 42)
    print("        智慧停車場管理系統 (CLI)")
    print("=" * 42)
    print("1. 車輛入場")
    print("2. 車輛出場與繳費")
    print("3. 查詢在場車輛")
    print("4. 檢視停車場剩餘車位")
    print("5. 檢視歷史出場紀錄")
    print("0. 離開系統")
    print("=" * 42)


def main():
    lot = ParkingLot(name="智慧停車場", car_spots=5, moto_spots=5, ev_spots=2)

    while True:
        print_menu()
        choice = input("請選擇功能 (0-5): ").strip()

        if choice == "1":
            plate = input("請輸入車牌號碼 (例如 ABC-1234): ").strip()
            print("車種選項: car (汽車), motorcycle (機車), ev (電動車)")
            v_type = input("請輸入車種 (預設 car): ").strip().lower() or "car"
            ok, msg = lot.park_car(plate, v_type)
            print(msg)

        elif choice == "2":
            plate = input("請輸入欲出場的車牌號碼: ").strip()
            ok, msg, _ = lot.exit_car(plate)
            print(msg)

        elif choice == "3":
            plate = input("請輸入欲查詢的車牌號碼: ").strip()
            car = lot.find_car(plate)
            if car:
                print(
                    f"找到車輛：{car.plate} | 車種：{car.vehicle_type} | "
                    f"車格：{car.spot_id} | 入場時間：{car.entry_time.strftime('%Y-%m-%d %H:%M:%S')}"
                )
            else:
                print(f"目前場內查無車牌：{plate.upper()}")

        elif choice == "4":
            status = lot.get_status()
            print("\n--- 目前車位狀態 ---")
            for v_type, info in status.items():
                print(f"{v_type:10s} | 總數: {info['total']} | 已停: {info['occupied']} | 剩餘: {info['available']}")

        elif choice == "5":
            if not lot.history:
                print("目前尚無歷史出場紀錄。")
            else:
                print("\n--- 歷史出場紀錄 ---")
                for idx, rec in enumerate(lot.history, start=1):
                    print(
                        f"{idx}. {rec['plate']} ({rec['vehicle_type']}) | "
                        f"車格 {rec['spot_id']} | {rec['hours']} hr | NT$ {rec['fee']}"
                    )

        elif choice == "0":
            print("感謝使用智慧停車場管理系統，再見！")
            break

        else:
            print("無效的選項，請重新輸入。")


if __name__ == "__main__":
    main()
