def clock_in(records):
    """
    Thêm nhân viên mới chấm công vào hệ thống. Mã nhân viên phải duy nhất.
    """
    print("\n--- CHẤM CÔNG VÀO (CLOCK-IN) ---")
    emp_id = input("Nhập mã nhân viên: ").strip()
    
    # Kiểm tra trùng lặp Mã NV trong List
    for r in records:
        if r["id"] == emp_id:
            print(f"❌ Lỗi: Mã nhân viên '{emp_id}' đã tồn tại trong hệ thống!")
            return
            
    name = input("Nhập tên nhân viên: ").strip()
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    
    # Tạo mới bản ghi với tuple (Giờ Vào, None)
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }
    records.append(new_record)
    print(f"✔️ Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")


def clock_out(records):
    """
    Tìm nhân viên và tiến hành cập nhật Giờ Ra bằng cách ghi đè hoàn toàn Tuple.
    """
    print("\n--- CHẤM CÔNG RA (CLOCK-OUT) ---")
    emp_id = input("Nhập mã nhân viên cần chấm công ra: ").strip()
    
    for r in records:
        if r["id"] == emp_id:
            time_out = input("Nhập giờ ra (HH:MM): ").strip()
            
            # Trích xuất Giờ Vào cũ từ tuple hiện tại
            time_in_old = r["times"][0]
            
            # GHI ĐÈ TUPLE: Tạo tuple mới hoàn toàn và gán đè lại vào key 'times'
            r["times"] = (time_in_old, time_out)
            
            print(f"✔️ Thành công: Đã cập nhật giờ ra lúc {time_out} cho nhân viên {emp_id}!")
            return
            
    print(f"❌ Lỗi: Không tìm thấy nhân viên có mã '{emp_id}'!")