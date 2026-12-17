def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc


tuoi = int(input())
gia_goc = int(input())

gia_mac_dinh = tinh_gia_ve(tuoi)
gia_moi = tinh_gia_ve(gia_goc=gia_goc, tuoi=tuoi)

print(f"{gia_mac_dinh:.0f}")
print(f"{gia_moi:.0f}")