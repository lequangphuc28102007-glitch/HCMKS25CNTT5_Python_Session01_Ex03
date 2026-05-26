# cân nặng của bệnh nhân bị ghi nhận dưới dạng chuỗi ký tự (string) thay vì số thực (float)
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---");
name_patient = input("Nhập tên bệnh nhân : ");
weight = float(input("Nhập cân nặng bệnh nhân : "));

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---");
print("Bệnh nhân : ", name_patient);
print("Cân nặng đã nhập : ", weight);

# Trường nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight));