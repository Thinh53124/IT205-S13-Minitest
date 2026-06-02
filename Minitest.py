parking_list = [
    {"id": 1, "vehicle_type": "Xe máy", "vehicle_owner": "Nguyen Van A"}
]

while True:
    print("\n==========================================")
    print("      QUẢN LÝ BÃI XE - SMART PARKING      ")
    print("==========================================")
    print("1. Thêm xe mới vào bãi ")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (id)")
    print("4. Xóa xe khỏi bãi (khi xe ra)") 
    print("5. Thoát chương trình")
    print("==========================================")
    choose = input("Vui lòng nhập lựa chọn của bạn (1-5): ")

    match choose:
        case "1":
            if parking_list:
                new_id = max(vehicle["id"] for vehicle in parking_list) + 1
            else:
                new_id = 1

            while True:
                vehicle_type = input(
                    "Nhập loại xe (1 - Xe máy | 2 - Ô tô): "
                ).strip()

                if vehicle_type == "1":
                    vehicle_type = "Xe máy"
                    break
                elif vehicle_type == "2":
                    vehicle_type = "Ô tô"
                    break
                else:
                    print("Vui lòng nhập 1 hoặc 2!")

            while True:
                vehicle_owner = input("Nhập tên chủ xe: ").strip()

                if vehicle_owner == "":
                    print("Tên chủ xe không được để trống!")
                    continue
                break

            parking_list.append({
                "id": new_id,
                "vehicle_type": vehicle_type,
                "vehicle_owner": vehicle_owner
            })

            print("Đã thêm xe mới thành công!")
        
        case "2":
            if not parking_list:
                print("Không có xe nào trong bãi!")
                continue
            print(f"{'ID':<3} | {'Loại xe':<7} | {'Chủ xe':<20}")
            for vehicle in parking_list:
                vehicle_id = vehicle["id"]
                vehicle_type = vehicle["vehicle_type"]
                vehicle_owner = vehicle["vehicle_owner"]
                print(f"{vehicle_id:<3} | {vehicle_type:<7} | {vehicle_owner:<20}")

        case "3":
            if not parking_list:
                print("Không có xe nào trong bãi!")
                continue
            search_id = input("Nhập ID xe cần tìm: ")

            found = False

            for vehicle in parking_list:
                if vehicle["id"] == search_id:
                    print("\nThông tin xe:")
                    print(f"ID: {vehicle['id']}")
                    print(f"Loại xe: {vehicle['vehicle_type']}")
                    print(f"Chủ xe: {vehicle['vehicle_owner']}")
                    found = True
                    break

            if not found:
                print("Không tìm thấy xe có ID này!")