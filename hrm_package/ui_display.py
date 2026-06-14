from tabulate import tabulate

def display_records(records):
    """
    Hiển thị danh sách hồ sơ chấm công dưới dạng bảng đẹp mắt.
    Thay thế giá trị None của Giờ Ra thành '[Đang làm việc]'.
    """
    print("\n--- BẢNG CHẤM CÔNG NGÀY ---")
    if not records:
        print("Hiện tại chưa có dữ liệu chấm công.")
        return

    table_data = []
    for r in records:
        clock_in = r["times"][0]
        # Xử lý nếu chưa có giờ ra (None)
        clock_out = r["times"][1] if r["times"][1] is not None else "[Đang làm việc]"
        table_data.append([r["id"], r["name"], clock_in, clock_out])
    
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    # In dữ liệu dạng bảng lưới chuyên nghiệp
    print(tabulate(table_data, headers=headers, tablefmt="grid"))