try:
    a = float(input())
    b = float(input())
    c = float(input())
except Exception as e:
    print("Nhập sai, vui long nhập lại",e)
else:
    trung_binh = (a + b + c) / 3
    print(trung_binh)