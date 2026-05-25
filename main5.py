print("===== HỆ THỐNG KIOSK PHÂN LUỒNG TỰ PHỤC VỤ =====")

patient_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ")

patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 35): "))

spo2_level = float(input("Nhập chỉ số SpO2 (%) của bệnh nhân (Ví dụ: 98): "))

heart_rate = int(input("Nhập nhịp tim của bệnh nhân (nhịp/phút) (Ví dụ: 75): "))

has_insurance = input(
    "Bệnh nhân có thẻ BHYT không? "
    "(Vui lòng chỉ nhập 'yes' hoặc 'no'): ").lower()


if spo2_level < 90 or heart_rate > 120:
    triage_level = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"

else:
    triage_level = "XANH - KHÁM THƯỜNG"

basic_fee = 500000

if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0

elif has_insurance == "yes":
    hospital_fee = basic_fee * 0.5

else:
    hospital_fee = basic_fee

print("\n")
print("===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")

print(f"Họ tên bệnh nhân : {patient_name}")
print(f"Tuổi : {patient_age}")
print(f"SpO2 : {spo2_level}%")
print(f"Nhịp tim : {heart_rate} nhịp/phút")

print("-----------------------------------")
print(f"PHÂN LUỒNG Y KHOA : {triage_level}")
print("-----------------------------------")

print(f"Tạm ứng viện phí : {hospital_fee:,.0f} VND")


print("\n")
print("===== NHẬT KÝ HỆ THỐNG =====")

print(f"patient_name = {patient_name} | {type(patient_name)}")
print(f"patient_age = {patient_age} | {type(patient_age)}")
print(f"spo2_level = {spo2_level} | {type(spo2_level)}")
print(f"heart_rate = {heart_rate} | {type(heart_rate)}")
print(f"has_insurance = {has_insurance} | {type(has_insurance)}")
print(f"hospital_fee = {hospital_fee} | {type(hospital_fee)}")
