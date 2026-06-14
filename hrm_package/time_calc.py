from datetime import datetime

def evaluate_flex_time(records):
    """
    Đánh giá vi phạm chuyên sâu dựa trên luật đi muộn 90 phút và làm đủ 9 tiếng.
    """
    print("\n--- ĐÁNH GIÁ VI PHẠM (FLEX-TIME) ---")
    fmt = "%H:%M"
    # Mốc thời gian giới hạn đi muộn (Tối đa đến 10:00)
    limit_in = datetime.strptime("10:00", fmt)
    
    has_checked_data = False
    
    for r in records:
        clock_in_str, clock_out_str = r["times"]
        
        # Bỏ qua các nhân viên chưa hoàn thành chấm công ra
        if clock_out_str is None:
            continue
            
        has_checked_data = True
        t_in = datetime.strptime(clock_in_str, fmt)
        t_out = datetime.strptime(clock_out_str, fmt)
        
        # 1. Kiểm tra vi phạm đi muộn quá 90 phút (sau 10:00)
        if t_in > limit_in:
            print(f"🚨 {r['id']} - Vi phạm: Đến muộn quá 90 phút (Vào lúc {clock_in_str}).")
        else:
            # 2. Nếu giờ vào hợp lệ, tính toán tổng số giờ làm (Yêu cầu đủ 9 tiếng)
            duration = t_out - t_in
            total_hours = duration.total_seconds() / 3600  # Đổi giây sang giờ
            
            if total_hours < 9:
                print(f"🚨 {r['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Làm {total_hours:.2f}h).")
            else:
                print(f"✨ {r['id']} - Hợp lệ: Hoàn thành ca làm việc ({total_hours:.2f}h).")
                
    if not has_checked_data:
        print("Không có dữ liệu nhân viên nào đủ cả Giờ Vào và Giờ Ra để đánh giá.")
        