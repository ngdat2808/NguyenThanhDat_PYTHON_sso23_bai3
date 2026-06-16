

def check_duplicate_id(flight_id, flight_list):
    for flight in flight_list:
        if flight_id == flight['flight_id']:
            print("MÃ ID này đã tồn tại!")
            return
        
    while True: 
        try:
            passengers = int(input("Nhập số lượng hành khách: "))
            if passengers <= 0:
                print("Số lượng hành khách phải lớn hơn 0!")
                continue
            else:
                break
        except ValueError:
            print("Số lượng hành khách phải là số nguyên!")
    
    depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()

    while True:
        try:
            duration = int(input("Nhập số phút bay: ").strip())
            if duration <= 0:
                print("Số phút bay phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")
            
    new_flight = {
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time,
        "duration": duration
    }

    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id} thành công!")
