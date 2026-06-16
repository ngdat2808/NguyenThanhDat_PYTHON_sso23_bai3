import math


def display_list(flights):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flights, start=1):
        prevention = math.ceil(flight["passengers"] / 10)

        print(f"{index}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {prevention} thùng nước.")
