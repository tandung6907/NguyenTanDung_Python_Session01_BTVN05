
# THIẾT KẾ DỮ LIỆU
# INPUT (5 trường, input() luôn trả về str):
#   - full_name    : str  -> chuẩn hóa bằng strip() + title()
#   - patient_id   : str  -> chuẩn hóa bằng strip() + upper()
#   - temperature  : str  -> ép kiểu float (đơn vị: °C, ví dụ: 37.5)
#   - heart_rate   : str  -> ép kiểu int   (đơn vị: lần/phút, ví dụ: 80)
#   - body_weight  : str  -> ép kiểu float (đơn vị: kg, ví dụ: 65.5)
#
# OUTPUT:
#   1. Phiếu Khám Bệnh Điện Tử (đẹp, dễ đọc)
#   2. Log hệ thống (tên biến + kiểu dữ liệu để kiểm tra chuẩn hóa)
#
# LUỒNG XỬ LÝ: Thu thập -> Xử lý -> In phiếu -> In log
#
# NGĂN CHẶN CRASH: Dùng try/except quanh các bước ép kiểu số;
# nếu người dùng nhập sai định dạng sẽ thông báo lỗi thay vì crash.

# KHỐI 1: THU THẬP THÔNG TIN
print('=' * 55)
print('     KIOSK KHAI BÁO Y TẾ - BỆNH VIỆN SỨC KHỎE VÀNG')
print('=' * 55)
print('Vui lòng nhập đầy đủ thông tin bên dưới:\n')

full_name       = input('Họ và tên bệnh nhân        : ')
patient_id      = input('Mã bệnh nhân               : ')
temperature_raw = input('Nhiệt độ cơ thể (°C)       : ')
heart_rate_raw  = input('Nhịp tim (lần/phút)        : ')
body_weight_raw = input('Cân nặng (kg)              : ')

# KHỐI 2: XỬ LÝ & CHUẨN HÓA DỮ LIỆU
# Chuẩn hóa chuỗi
full_name  = full_name.strip().title()
patient_id = patient_id.strip().upper()

# Ép kiểu số — bắt lỗi nếu người dùng nhập sai định dạng (ngăn crash)
try:
    temperature = float(temperature_raw.strip())  # str -> float
    heart_rate  = int(heart_rate_raw.strip())     # str -> int
    body_weight = float(body_weight_raw.strip())  # str -> float
except ValueError:
    print('\n[LỖI] Dữ liệu sinh hiệu không hợp lệ. Vui lòng nhập lại số đúng định dạng.')
    exit()

# KHỐI 3: IN PHIẾU KHÁM BỆNH ĐIỆN TỬ
print('\n' + '=' * 55)
print('          PHIẾU KHÁM BỆNH ĐIỆN TỬ')
print('=' * 55)
print(f'  Họ và tên   : {full_name}')
print(f'  Mã bệnh nhân: {patient_id}')
print('-' * 55)
print(f'  Nhiệt độ    : {temperature} °C')
print(f'  Nhịp tim    : {heart_rate} lần/phút')
print(f'  Cân nặng    : {body_weight} kg')
print('=' * 55)
print(' Khai báo thành công. Vui lòng chờ được gọi số.')
print('=' * 55)

# KHỐI 4: IN LOG HỆ THỐNG (kiểm tra kiểu dữ liệu sau chuẩn hóa)
print('\n--- LOG HỆ THỐNG ---')
print(f'full_name   = {full_name!r:<25} | type: {type(full_name).__name__}')
print(f'patient_id  = {patient_id!r:<25} | type: {type(patient_id).__name__}')
print(f'temperature = {temperature!r:<25} | type: {type(temperature).__name__}')
print(f'heart_rate  = {heart_rate!r:<25} | type: {type(heart_rate).__name__}')
print(f'body_weight = {body_weight!r:<25} | type: {type(body_weight).__name__}')
print('--------------------')