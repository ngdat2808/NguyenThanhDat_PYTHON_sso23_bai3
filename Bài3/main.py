from package_core.logistics import display_list
from package_core.manager import check_duplicate_id
from utils.time_helper import landing
from utils.time_helper import initialize_log_directory

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]


while True:
    choice = input("""
===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
1. Hiển thị lịch trình và Thống kê hậu cần
2. Tiếp nhận chuyến bay mới
3. Tính thời gian hạ cánh dự kiến (ETA)
4. Khởi tạo thư mục lưu trữ log hệ thống
5. Thoát chương trình
==================================================
Nhập lựa chọn của bạn:""")
    match choice:
        case '1':
            display_list(flights)
        case '2':
            flight_id = input("Nhập MÃ chuyến bay: ").strip().upper()

            while flight_id == "":
                flight_id = input("MÃ chuyến bay không được để trống! Vui lòng nhập lại: ").strip().upper()

            check_duplicate_id(flight_id, flights)
        case '3':
            landing(flights)
        case '4':
            initialize_log_directory()
        case '5':
            print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
            break