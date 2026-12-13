try:
    a = float(input())
    b = float(input())
    c = float(input())

    if a <= 0 or b <= 0 or c <= 0 or \
       a + b <= c or a + c <= b or b + c <= a:
        print("Không hợp lệ")

    elif abs(a - b) < 0.0001 and abs(b - c) < 0.0001:
        print("Đều")

    else:
        canh = sorted([a, b, c])
        x, y, z = canh

        vuong = abs(x*x + y*y - z*z) < 0.0001
        can = abs(a-b) < 0.0001 or abs(a-c) < 0.0001 or abs(b-c) < 0.0001

        if vuong and can:
            print("Vuông cân")
        elif vuong:
            print("Vuông")
        elif can:
            print("Cân")
        else:
            print("Thường")

except ValueError:
    print("Cần nhập số")