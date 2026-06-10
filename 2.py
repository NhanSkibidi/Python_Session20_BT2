data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi: thiếu MMR
    ("Optimus", 100, "N/A")   # Lỗi: MMR không hợp lệ
]
def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_records(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for record in player_records:
        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]
            bonus = calculate_bonus(matches, int(mmr))
            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            print(f"Tuyển thủ {record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"Tuyển thủ {record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")

process_records(data)
