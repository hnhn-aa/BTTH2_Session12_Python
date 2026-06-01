saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

choice = ""

while True:
    choice = input('''
    
            HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK
                   
    1. Xem danh sách sổ tiết kiệm
    2. Mở sổ tiết kiệm mới
    3. Cập nhật thông tin sổ tiết kiệm
    4. Tất toán hoặc xóa sổ tiết kiệm
    5. Tính lãi dự kiến khi đến hạn
    6. Kiểm tra điều kiện rút trước hạn
    7. Thoát chương trình
                   
    Mời bạn chọn chức năng (1-7): ''').strip()

    match choice:
        case "1":
            print("--- DANH SÁCH SỔ TIẾT KIỆM ---")
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                for i, value in enumerate(saving_accounts):
                    print(f"{i+1}. Mã số: {value['account_id']} | Khách hàng: {value['customer_name']} | Số tiền gửi: {value['balance']}đ | Kỳ hạn: {value['term_months']} tháng | Lãi suất: {value['interest_rate']}%/năm | Trạng thái: {value['status']}")
                print("-" * 75)
                print(f"Tổng số lượng sổ tiết kiệm: {len(saving_accounts)}")

        case "2":
            input_id = input("Nhập mã số tiết kiệm: ").strip().upper()
            check = False
            for acc in saving_accounts:
                if input_id == acc.get("account_id"):
                    check = True
                    print("Mã số tiết kiệm đã tồn tại!")
                    break
            
            if not check:
                input_name = input("Nhập tên khách hàng: ").strip()
                if input_name == "":
                    print("Tên khách hàng không được để trống")
                    continue

                raw_balance = input("Nhập số tiền gửi: ").strip()
                raw_term = input("Nhập kỳ hạn gửi theo tháng: ").strip()
                if not raw_balance.isdigit() or not raw_term.isdigit():
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    continue
                
                input_balance = int(raw_balance)
                input_term = int(raw_term)
                if input_balance <= 0 or input_term <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                    continue

                raw_rate = input("Nhập lãi suất năm: ").strip()
                if raw_rate.count('.') <= 1 and raw_rate.replace('.', '', 1).isdigit():
                    input_rate = float(raw_rate)
                    if input_rate <= 0:
                        print("Lãi suất không hợp lệ!")
                        continue
                else:
                    print("Lãi suất không hợp lệ!")
                    continue

                new_account = {
                    "account_id": input_id,
                    "customer_name": input_name,
                    "balance": input_balance,
                    "term_months": input_term,
                    "interest_rate": input_rate,
                    "status": "active"
                }
                saving_accounts.append(new_account)
                print("Mở sổ tiết kiệm mới thành công!")

        case "3":
            input_id = input("Nhập mã số tiết kiệm cần cập nhật: ").strip().upper()
            check = False
            for acc in saving_accounts:
                if input_id == acc.get("account_id"):
                    check = True
                    if acc["status"] == "closed":
                        print("Không thể cập nhật số tiết kiệm đã tất toán!")
                        break

                    new_name = input("Nhập tên khách hàng mới: ").strip()
                    if new_name == "":
                        print("Tên khách hàng không được để trống")
                        break

                    raw_balance = input("Nhập số tiền gửi mới: ").strip()
                    raw_term = input("Nhập kỳ hạn mới theo tháng: ").strip()
                    if not raw_balance.isdigit() or not raw_term.isdigit():
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        break
                    
                    new_balance = int(raw_balance)
                    new_term = int(raw_term)
                    if new_balance <= 0 or new_term <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        break

                    raw_rate = input("Nhập lãi suất mới: ").strip()
                    if raw_rate.count('.') <= 1 and raw_rate.replace('.', '', 1).isdigit():
                        new_rate = float(raw_rate)
                        if new_rate <= 0:
                            print("Lãi suất không hợp lệ!")
                            break
                    else:
                        print("Lãi suất không hợp lệ!")
                        break

                    acc["customer_name"] = new_name
                    acc["balance"] = new_balance
                    acc["term_months"] = new_term
                    acc["interest_rate"] = new_rate
                    print("Cập nhật thông tin sổ tiết kiệm thành công!")
                    break
            
            if not check:
                print("Không tìm thấy mã số tiết kiệm")

        case "4":
            input_id = input("Nhập mã số tiết kiệm cần tất toán/xóa: ").strip().upper()
            check = False
            for acc in saving_accounts:
                if input_id == acc.get("account_id"):
                    check = True
                    if acc["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break
                    
                    acc["status"] = "closed"
                    print("Tất toán thành công sổ tiết kiệm. Trạng thái chuyển thành 'closed'.")
                    break
            
            if not check:
                print("Không tìm thấy mã số tiết kiệm")

        case "5":
            input_id = input("Nhập mã số tiết kiệm cần tính lãi dự kiến: ").strip().upper()
            check = False
            for acc in saving_accounts:
                if input_id == acc.get("account_id"):
                    check = True
                    if acc["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break

                    b = acc["balance"]
                    r = acc["interest_rate"]
                    t = acc["term_months"]
                    
                    expected_interest = (b * r * t) / 1200
                    total_received = b + expected_interest
                    
                    print(f"--- KẾT QUẢ TÍNH LÃI DỰ KIẾN ({input_id}) ---")
                    print(f"Tiền lãi dự kiến: {round(expected_interest, 2)}đ")
                    print(f"Tổng tiền nhận khi đến hạn: {round(total_received, 2)}đ")
                    break
            
            if not check:
                print("Không tìm thấy mã số tiết kiệm")

        case "6":
            input_id = input("Nhập mã số tiết kiệm cần kiểm tra rút tiền: ").strip().upper()
            check = False
            for acc in saving_accounts:
                if input_id == acc.get("account_id"):
                    check = True
                    if acc["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                        break

                    raw_actual_months = input("Nhập số tháng thực gửi: ").strip()
                    if not raw_actual_months.isdigit():
                        print("Số tháng thực gửi không hợp lệ!")
                        break
                    
                    actual_months = int(raw_actual_months)
                    if actual_months <= 0:
                        print("Số tháng thực gửi không hợp lệ!")
                        break

                    b = acc["balance"]
                    t_goc = acc["term_months"]
                    r_goc = acc["interest_rate"]

                    if actual_months < t_goc:
                        applied_rate = 0.5
                        months_to_calc = actual_months
                        print(f"Lưu ý: Khách hàng rút trước hạn. Áp dụng lãi suất không kỳ hạn: {applied_rate}%/năm.")
                    else:
                        applied_rate = r_goc
                        months_to_calc = t_goc
                        print(f"Khách hàng gửi đủ hoặc quá kỳ hạn. Áp dụng lãi suất gốc: {applied_rate}%/năm dựa trên kỳ hạn {months_to_calc} tháng.")

                    actual_interest = (b * applied_rate * months_to_calc) / 1200
                    total_received = b + actual_interest

                    print(f"--- KẾT QUẢ RÚT TIỀN THỰC TẾ ({input_id}) ---")
                    print(f"Số tháng tính lãi áp dụng: {months_to_calc} tháng")
                    print(f"Tiền lãi thực nhận: {round(actual_interest, 2)}đ")
                    print(f"Tổng tiền thực nhận: {round(total_received, 2)}đ")
                    break
            
            if not check:
                print("Không tìm thấy mã số tiết kiệm")

        case "7":
            print("Thoát chương trình. Cảm ơn bạn đã sử dụng TechBank!")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại")