import random


def may_chon():
    return random.choice(["keo", "bua", "bao"])


def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif (nguoi == "keo" and may == "bao"
          or nguoi == "bao" and may == "bua"
          or nguoi == "bua" and may == "keo"):
        return "Thắng"
    else:
        return "Thua"


nguoi = input()

if nguoi not in ["keo", "bua", "bao"]:
    print("Không hợp lệ")
else:
    may = may_chon()
    ket_qua = xac_dinh_ket_qua(nguoi, may)

    print(f"Máy chọn: {may}")
    print(ket_qua)