import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000"
]

while True:
    print("============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("--- DANH SÁCH TEM NHÃN ---")
        for p in product_list:
            parts = p.split('-')
            try:
                code, name, price, rating = parts
                price_int = int(price) if price.isdigit() else 0
                print(f"Mã: {code:<10} | Tên: {name:<20} | Giá: {price_int:,} VND | Rating: {rating}*")
            except ValueError:
                print(f"Bỏ qua sản phẩm [{parts[0]}] do sai cấu trúc dữ liệu.")

    elif choice == "2":
        product_list.sort(
            key=lambda p: (
                -float(p.split('-')[3]) if len(p.split('-')) > 3 else 0,
                int(p.split('-')[2]) if p.split('-')[2].isdigit() else float('inf')
            )
        )
        print("--- SẮP XẾP SẢN PHẨM ---")
        for i, p in enumerate(product_list, 1):
            print(f"{i}. {p}")

    elif choice == "3":
        prices = [
            int(p.split('-')[2]) for p in product_list
            if len(p.split('-')) > 2 and p.split('-')[2].isdigit()
        ]
        total = functools.reduce(lambda acc, x: acc + x, prices, 0)
        print("--- TỔNG GIÁ TRỊ KHO ---")
        print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

    elif choice == "4":
        print("Đóng hệ thống.")
        break
    else:
        print("Lựa chọn không hợp lệ.")
