# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Sử dụng phương thức .copy() để tạo một danh sách hoàn toàn độc lập
    new_prescription = old_prescription.copy()
    
    # Thực hiện thay đổi tên thuốc và gán ngược lại vào vị trí index 0
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # Thêm thuốc mới vào cuối danh sách của ngày hôm nay
    new_prescription.append("Oresol")
    
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)

# In kết quả ra màn hình Console theo yêu cầu
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)