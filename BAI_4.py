while True:
    total_input = input("\nNhập số phiểu đăng ký cần nhập")
    if total_input < "0" or total_input.strip() == "" or total_input.isalpha():
        print("Số nhập vào phải lớn hơn 0 \n kết thúc chương trình")
        break
    else:
        total_input = int(total_input)
        for ticket in range(total_input):
            raw_data = input("""Hãy nhập thông tin\nHọ tên | khóa học | Mã sv | EMAIL\n""")
            count_data = raw_data.count("|")
            
            student = raw_data.split("|")
            if count_data != 3:
                print("Dữ liệu nhập vào chưa đủ! , bỏ qua phiếu này!")
                continue
            # lấy ra từng info của học sinh đó
            student_name = student[0].strip().title()
            student_course = student[1].strip().upper()
            student_id = student[2].strip().upper()
            student_email = student[3].strip().lower()

            print(student)
          
            if student_name == "":
                print("Trường tên không được để trống , bỏ qua phiếu này")
                continue
            if student_course == "":
                print("Không được để trống trường khóa học , bỏ qua")
                continue
            if not student_email.endswith("@gmail.com") or student_email.count("@") != 1:
                print("Email không hợp lệ , bỏ qua phiếu này")
                continue
            if len(student_id) < 5:
                print("Mã học viên không hợp lệ , bỏ qua phiếu này")
                continue
            if student_name != "" and student_course != "" and (student_email.endswith("@gmail.com") or student_email.count("@") == 1):
                print("Đã nhập đủ!")
                print(f"""
    ================================
            Mã sinh viên {student_id}
            Họ và tên {student_name}
            Khóa học {student_course}
            email : {student_email}
    ===============================
                  """)
        