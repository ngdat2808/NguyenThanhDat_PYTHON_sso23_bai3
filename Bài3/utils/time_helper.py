from datetime import datetime, timedelta
import os

def landing(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")

    flight_id = input("Nhập MÃ chuyến bay: ").strip().upper()

    while flight_id == '':
        flight_id = input("MÃ không được để trống! Vui lòng nhập lại: ").strip().upper()

    found = False
    for flight in flights:
        if flight_id == flight['flight_id']:
            found = True
            
            depart_time = flight['depart_time']
            duration_minutes = flight['duration_min']

            depart_datetime = datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")

            time_delta = depart_datetime + timedelta(minutes=duration_minutes)

            print(f"-> Chuyến bay {flight['flight_id']} cất cánh lúc: {depart_datetime}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {time_delta}")
            
            break

    if not found:
        print(f"Không tìm thấy chuyến bay có mã {flight_id}")



def initialize_log_directory():
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    
    dir_name = "aviation_logs"
    
    try:
        if not os.path.exists(dir_name):
            print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
            
            os.mkdir(dir_name)
            print("[SYSTEM] Tạo thư mục thành công!")
        else:
            print(f"[SYSTEM] Thư mục '{dir_name}' đã tồn tại sẵn trên hệ thống.")
            
    except Exception:
        print("[SYSTEM] Đã xảy ra lỗi không thể khởi tạo thư mục!")