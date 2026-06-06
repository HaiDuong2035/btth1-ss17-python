raw_logs = []
processed_logs = []

table = str.maketrans('', '', '!@#$')

def clean_log():
    print('--- NẠP DỮ LIỆU LOG ---')
    input_text = input('Nhập chuỗi log thô (cách nhau bởi dấu ;): ')
    input_text = input_text.translate(table)
    raw_logs.append(input_text.split(';'))
    print('Đã làm sạch và lưu 2 dòng log vào hệ thống.')

def filter_alert_log(processed_logs):
    for raw_log in raw_logs:
        alert_log_list = [log for log in raw_log if 'ERROR' in log.upper() or 'CRITICAL' in log.upper()]
    print('--- LỌC CẢNH BÁO ---')
    print(f'Tìm thấy {len(alert_log_list)} cảnh báo nguy hiểm:')
    for log in alert_log_list:
        print(f'- {log}')
    processed_logs += alert_log_list

def encryption_IP_address():
    encryption_list = []
    for log in processed_logs:
        info_list =log.split(' ')
        new_info_list = []
        for info in info_list:
            if '.' in info:
                IP_list = info.split('.')
                IP_list[-1] = '*'
                IP_list[-2] = '*'
                info = '.'.join(IP_list)
            new_info_list.append(info)
        new_info_list = ' '.join(new_info_list)
        encryption_list.append(new_info_list)
    return encryption_list

def main():
    while True:
        print()
        choice = input('''============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4): ''')
        match choice:
            case '1':
                clean_log()
            case '2':
                if raw_logs:
                    filter_alert_log(processed_logs)
                else:
                    print('Chưa có dữ liệu log, vui lòng thực hiện chức năng 1')
            case '3':
                if raw_logs:
                    encryption_list = encryption_IP_address()
                    print('--- MÃ HÓA IP ---')
                    print('Báo cáo log an toàn:')
                    for i, log in enumerate(encryption_list):
                        print(f'{i+1}. {log}')
                else:
                    print('Chưa có dữ liệu log, vui lòng thực hiện chức năng 1')
            case '4':
                print('Kết thúc và thoát chương trình')
                break
            case _:
                print('Lựa chọn không hợp lệ')

main()