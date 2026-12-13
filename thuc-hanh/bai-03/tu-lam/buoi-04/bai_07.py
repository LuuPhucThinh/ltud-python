member = input()
paid = input()
admin = input()

hop_le = ["True", "False"]

if member not in hop_le or paid not in hop_le or admin not in hop_le:
    print("Dữ liệu không hợp lệ")
else:
    member = member == "True"
    paid = paid == "True"
    admin = admin == "True"

    if (member and paid) or admin:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")