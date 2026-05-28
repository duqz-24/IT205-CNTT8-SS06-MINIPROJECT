laptop_quantity = 0
phone_quantity = 0
tablet_quantity = 0
while True:
    print("\n==========MENU===========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        print("=========================================")
        print("BÁO CÁO TỒN KHO")
        print(f"Số lượng laptop trong kho: {laptop_quantity}")
        print(f"Số lượng điện thoại trong kho: {phone_quantity}")
        print(f"Số lượng máy tính bảng trong kho: {tablet_quantity}")   
    elif choice == "2":
        print("=========================================")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        product_choice = input("Chọn loại sản phẩm để nhập kho: ")
        if product_choice == "1":
            quantity = int(input("Nhập số lượng laptop cần nhập kho: "))
            laptop_quantity += quantity
            print(f"Đã nhập {quantity} laptop vào kho.")
        elif product_choice == "2":
            quantity = int(input("Nhập số lượng điện thoại cần nhập kho: "))
            phone_quantity += quantity
            print(f"Đã nhập {quantity} điện thoại vào kho.")
        elif product_choice == "3":
            quantity = int(input("Nhập số lượng máy tính bảng cần nhập kho: "))
            tablet_quantity += quantity
            print(f"Đã nhập {quantity} máy tính bảng vào kho.")
    elif choice == "3":
        print("=========================================")
        print("1. Laptop")
        print("2. Điện thoại")
        print("3. Máy tính bảng")
        product_choice = input("Chọn loại sản phẩm để xuất kho: ")
        if product_choice == "1":
            quantity = int(input("Nhập số lượng laptop cần xuất kho: "))
            if quantity <= laptop_quantity:
                laptop_quantity -= quantity
                print(f"Đã xuất {quantity} laptop khỏi kho.")
            else:
                print("Số lượng laptop trong kho không đủ.")
        elif product_choice == "2":
            quantity = int(input("Nhập số lượng điện thoại cần xuất kho: "))
            if quantity <= phone_quantity:
                phone_quantity -= quantity
                print(f"Đã xuất {quantity} điện thoại khỏi kho.")
            else:
                print("Số lượng điện thoại trong kho không đủ.")
        elif product_choice == "3":
            quantity = int(input("Nhập số lượng máy tính bảng cần xuất kho: "))
            if quantity <= tablet_quantity:
                tablet_quantity -= quantity
                print(f"Đã xuất {quantity} máy tính bảng khỏi kho.")
            else:
                print("Số lượng máy tính bảng trong kho không đủ.")

    elif choice == "4":
        print("=========================================")
        if laptop_quantity > 10 and phone_quantity > 10 and tablet_quantity > 10:
            print("Cảnh báo: Không có sản phẩm nào trong kho thấp!")
        if laptop_quantity < 10:
            print("Cảnh báo: Số lượng laptop trong kho thấp!")
        if phone_quantity < 10:
            print("Cảnh báo: Số lượng điện thoại trong kho thấp!")
        if tablet_quantity < 10:
            print("Cảnh báo: Số lượng máy tính bảng trong kho thấp!")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")