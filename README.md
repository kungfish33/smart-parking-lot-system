# 智慧停車場管理系統 (Smart Parking Lot System)

本專案為資料結構課程期末專題，使用 Python 實作具雜湊表（Hash Table / `dict`）O(1) 查詢效率的智慧停車場管理系統。

## 專案目錄結構

```text
smart-parking-lot-system/
├── main.py                  # 主程式 CLI 互動介面
├── README.md                # 專案說明文件
├── .gitignore               # Git 忽略清單
├── src/
│   ├── __init__.py
│   ├── models.py            # Car 與 ParkingSpot 類別定義
│   └── parking_lot.py       # ParkingLot 核心邏輯與費率計算
└── tests/
    └── test_parking_lot.py  # 單元測試
```

## 核心功能

* **車輛入場 (`park_car`)**：自動依車種（`car`、`motorcycle`、`ev`）分配可用停車格，並防止重複入場。
* **車輛出場與計費 (`exit_car`)**：自動計算停車時數（未滿 1 小時以 1 小時計），釋放停車格並寫入歷史紀錄。
* **O(1) 車牌查詢 (`find_car`)**：透過 Python `dict`（底層為 Hash Table）以車牌號碼快速查詢車輛所在車格與入場時間。
* **即時車位統計 (`get_status`)**：顯示各車種總車位、已停數量與剩餘空位。

## 資料結構比較

| 資料結構 | 應用場景 | 時間複雜度 | 說明 |
| :--- | :--- | :--- | :--- |
| Hash Table (`dict`) | 在場車輛查詢 (`active_cars`) | O(1) | 以車牌為 Key，大幅優於線性搜尋 |
| Hash Table (`dict`) | 費率查找 (`HOURLY_RATES`) | O(1) | 以車種直接對應每小時費率 |
| List (`list`) | 歷史出場紀錄 (`history`) | O(1) 附加 | 依出場順序儲存完整紀錄 |

## 執行方式

1. **啟動主程式**：
   ```bash
   python main.py
   ```

2. **執行單元測試**：
   ```bash
   python -m unittest discover -s tests
   ```

## 作者

* 龔重瑜 (`kungfish33`)
