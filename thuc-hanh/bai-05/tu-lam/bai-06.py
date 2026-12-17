import random


def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    dap_an = a + b

    return a, b, dap_an


def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    else:
        return 0


a, b, dap_an = tao_cau_hoi()

print(f"Tính: {a} + {b} = ?")

tra_loi = int(input())

diem = cham_cau_tra_loi(tra_loi, dap_an)

if tra_loi == dap_an:
    print("Chính xác!")
else:
    print(f"Chưa đúng. Đáp án là {dap_an}")

print(f"Điểm: {diem}")