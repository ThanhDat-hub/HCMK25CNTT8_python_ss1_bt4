print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
patient_id = input("Nhập mã bệnh nhân: ")
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))

print("----------------------------------")
print("Mã bệnh nhân:", patient_id)
print("Nhiệt độ cơ thể:", temperature, "độ C")
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("Thông báo: Dữ liệu hợp lệ. Monitor sẵn sàng kết nối!")

#Input
#patient_id: str
#temperature: str
#heart_rate: str

#Output
#temperature về float
#heart_rate về int

# có 2 giải pháp:
#Giải pháp 1: Ép kiểu trực tiếp khi nhập
#Giải pháp 2: Nhập dữ liệu dưới dạng chuỗi sau đó ép kiểu sau khi nhập

#So sánh:
#| Tiêu chí    | Giải pháp 1 | Giải pháp 2    
#| Bộ nhớ      | Ít biến hơn | Nhiều biến hơn 
#| Độ ngắn gọn | Ngắn hơn    | Dài hơn            

#Chọn giải pháp
#Giải pháp 1: Ép kiểu trực tiếp khi nhập
#code nhanh
#sử lý nhanh