import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",         
    "P05-Bao Da Điện Thoại-150000VND-4.2" 
]

def parse_product_string(product_str: str) -> dict:
    """
    Hàm bổ trợ (Helper function) dùng để tách và kiểm tra tính hợp lệ của chuỗi sản phẩm.
    Trả về một từ điển chứa thông tin đã ép kiểu, hoặc ném lỗi nếu dữ liệu không hợp lệ.
    """
    parts = product_str.split('-')
    
    if len(parts) != 4:
        
        sp_id = parts[0] if len(parts) > 0 else "Không xác định"
        raise IndexError(f"Bỏ qua sản phẩm [{sp_id}] do sai cấu trúc dữ liệu.")
    
    sp_id, name, price_raw, rating_raw = parts
    
    
    if not price_raw.isdigit():
        raise ValueError(f"Bỏ qua sản phẩm [{sp_id}] do Giá tiền '{price_raw}' không hợp lệ (chứa chữ cái).")
        
    try:
        price = int(price_raw)
        rating = float(rating_raw)
    except ValueError:
        raise ValueError(f"Bỏ qua sản phẩm [{sp_id}] do lỗi định dạng số liệu (Giá/Rating).")
        
    return {
        "id": sp_id,
        "name": name,
        "price": price,
        "rating": rating
    }

def display_product_labels() -> None:
    """
    Chức năng 1: Hiển thị tem nhãn sản phẩm bằng str.format_map() và Advanced F-String.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")
    
    label_template = "Mã: {id:<10} | Tên: {name:<22} | Giá: {formatted_price} VND | Rating: {rating}*"
    
    for item in product_list:
        try:
            prod_data = parse_product_string(item)
            
            prod_data["formatted_price"] = f"{prod_data['price']:,}"
            
            print(label_template.format_map(prod_data))
            
        except (IndexError, ValueError) as e:
            print(f"[LỖI ĐỊNH DẠNG] {e}")

def sort_products_smart() -> None:
    """
    Chức năng 2: Sắp xếp sản phẩm thông minh bằng list.sort() kết hợp key và lambda.
    Ưu tiên Rating từ cao xuống thấp, sau đó tới Giá từ thấp đến cao.
    """
    global product_list
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    
    valid_products = []
   
    for item in product_list:
        try:
            prod_data = parse_product_string(item)
            valid_products.append((item, prod_data))
        except (IndexError, ValueError):
            continue 
            
    if not valid_products:
        print("Không có dữ liệu hợp lệ để sắp xếp.")
        return

    valid_products.sort(key=lambda x: (-x[1]["rating"], x[1]["price"]))
    
    product_list = [item[0] for item in valid_products]
    
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for idx, item in enumerate(product_list, 1):
        print(f"{idx}. {item}")

def calculate_total_inventory_value() -> int:
    """
    Chức năng 3: Tính tổng giá trị kho hàng bằng cách sử dụng List Comprehension và functools.reduce().
    """
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    
    prices = []
    for item in product_list:
        try:
            prod_data = parse_product_string(item)
            prices.append(prod_data["price"])
        except (IndexError, ValueError):
            continue
            
    if not prices:
        print("Tổng giá trị các mặt hàng hiện tại là: 0 VND.")
        return 0
        
    total_value = functools.reduce(lambda acc, price: acc + price, prices)
    
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value

def main() -> None:
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            display_product_labels()
        elif choice == '2':
            sort_products_smart()
        elif choice == '3':
            calculate_total_inventory_value()
        elif choice == '4':
            print("\nĐóng hệ thống. Cảm ơn bạn đã sử dụng E-Commerce Analytics!")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()