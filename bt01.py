raw_logs = []
processed_logs = []


# CÁC HÀM NGHIỆP VỤ (BUSINESS LOGIC)


def clean_and_load_logs(raw_input_string):
    """
    Làm sạch chuỗi log thô bằng cách loại bỏ các ký tự đặc biệt (!@#$) 
    sử dụng maketrans và translate, sau đó tách thành danh sách.
    
    Args:
        raw_input_string (str): Chuỗi log thô do người dùng nhập.
    Returns:
        None (Cập nhật trực tiếp vào biến toàn cục raw_logs)
    """
    global raw_logs
    
    # Tạo bảng ánh xạ: tham số thứ 3 là các ký tự cần xóa bỏ
    mapping_table = str.maketrans('', '', '!@#$')
    
    # Dùng translate để làm sạch chuỗi tốc độ cao
    cleaned_string = raw_input_string.translate(mapping_table)
    
    # Tách chuỗi thành mảng dựa trên dấu chấm phẩy và loại bỏ khoảng trắng thừa
    log_entries = cleaned_string.split(';')
    
    # Thêm vào raw_logs (chỉ thêm những chuỗi không bị rỗng sau khi strip)
    raw_logs.extend([log.strip() for log in log_entries if log.strip()])
    
    print(f"Đã làm sạch và lưu {len(log_entries)} dòng log vào hệ thống.")

def filter_critical_logs():
    """
    Lọc ra các dòng log chứa cảnh báo nguy hiểm (ERROR/CRITICAL) 
    bằng kỹ thuật List Comprehension.
    
    Returns:
        None (Cập nhật trực tiếp vào biến toàn cục processed_logs)
    """
    global raw_logs, processed_logs
    
    # Bẫy 1: Dữ liệu rỗng
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return

    # List Comprehension: Lọc các log có chứa "ERROR" hoặc "CRITICAL" (Không phân biệt hoa thường)
    processed_logs = [
        log for log in raw_logs 
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]
    
    print("\n--- LỌC CẢNH BÁO ---")
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")

def mask_ip_addresses():
    """
    Che giấu (Masking) 2 dải số cuối của địa chỉ IP trong log nguy hiểm.
    Bắt lỗi nếu không có IP thì giữ nguyên chuỗi.
    
    Returns:
        list: Danh sách các log đã được mã hóa IP.
    """
    # Bẫy 1: Dữ liệu rỗng
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []
    
    if not processed_logs:
        print("Không có log nguy hiểm nào cần mã hóa.")
        return []

    masked_logs = []
    
    for log in processed_logs:
        # Tách log thành từng từ để tìm IP
        words = log.split()
        
        for i, word in enumerate(words):
            # Nhận diện cơ bản địa chỉ IPv4 (có 3 dấu chấm)
            if word.count('.') == 3:
                ip_parts = word.split('.')
                
                # Che giấu 2 octet cuối
                ip_parts[2] = '*'
                ip_parts[3] = '*'
                
                # Ghép lại IP đã mã hóa và gán đè vào từ trong danh sách
                masked_ip = '.'.join(ip_parts)
                words[i] = masked_ip
                
        # Ghép các từ lại thành chuỗi log hoàn chỉnh (Bẫy 2: Nếu không có IP, chuỗi vẫn được ghép lại y nguyên)
        masked_log = ' '.join(words)
        masked_logs.append(masked_log)
        
    # Yêu cầu bắt buộc: Return danh sách log đã mã hóa
    return masked_logs


# HÀM CHÍNH (MAIN LOOP)

def main():
    """Hàm điều khiển luồng chính của giao diện dòng lệnh."""
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == '1':
            print("\n--- NẠP DỮ LIỆU LOG ---")
            raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
            clean_and_load_logs(raw_input)
            
        elif choice == '2':
            filter_critical_logs()
            
        elif choice == '3':
            # Gọi hàm và hứng giá trị return
            final_logs = mask_ip_addresses()
            if final_logs:
                print("\n--- MÃ HÓA IP ---")
                print("Báo cáo log an toàn:")
                for i, log in enumerate(final_logs, 1):
                    print(f"{i}. {log}")
                    
        elif choice == '4':
            print("Đã lưu lịch sử phân tích. Đóng hệ thống thành công!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 4.")

main()