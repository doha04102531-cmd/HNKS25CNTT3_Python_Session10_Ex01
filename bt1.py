cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True :
    choice = input("""
    ============================================
    SHOPEE CART MANAGEMENT SYSTEM
    ============================================
    1. Xem chi tiêt giỏ hàng & Tính tổng tiên
    2. Thêm sản phẩm mới / Cộng dôn sô lượng
    3. Cập nhật sô lượng của một sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    ============================================
    Mời bạn chọn chức năng (1-5):""")

    if choice == '1':
        print('--- CHI TIẾT ĐƠN HÀNG ---')
        print(f'{'STT':<3} | {'MÃ SP':<5} | {'Tên Sản Phẩm':<20} | {'SL':<3} | {'Đơn Giá':<10} | {'Thành Tiền':<10}')
        print('-'*70)
        total_amount = 0
        total_order = 0
        for i, item in enumerate(cart_items):
            id = item[0]
            product = item[1]
            quantity = item[2]
            into_money = item[3]  

            sum = quantity * into_money

            total_amount += sum
            total_order += quantity
            print(f'{i :<3} | {id :<5} | {product :<20} | {quantity :<3} | {into_money :<10} | {into_money :<10}')
        print('-'*70)
        print(f'=> Tổng số lượng sản phẩm trong giỏ hàng: {total_order}')
        print(f'=> TỔNG TIỀN THANH TOÁN: {total_amount:,}đ')

    elif choice == '2':
        print('\n--- THÊM SẢN PHẨM / CỘNG DỒN SỐ LƯỢNG ---')
        id_input = input('Nhập vào mã sản phẩm: ').strip().upper()
        
        found = False
        for item in cart_items:
            if id_input == item[0]:
                found = True
                quantity_str = input('Sản phẩm đã tồn tại. Nhập số lượng muốn thêm: ').strip()
                
                if not quantity_str.isdigit():
                    print("Lỗi: Số lượng phải là một số nguyên dương hợp lệ!")
                else:
                    quantity_add = int(quantity_str)
                    
                    if quantity_add <= 0:
                        print("Lỗi: Số lượng thêm vào phải lớn hơn 0!")
                    else:
                        item[2] += quantity_add
                        print(f"Đã cộng dồn thành công! Số lượng mới của {item[1]} là: {item[2]}")
                break 
        
       
        if not found:
            product_name = input('Nhập tên sản phẩm mới: ').strip()
            quantity_str = int(input('Nhập số lượng: ').strip())
            price_str = float(input('Nhập đơn giá: ').strip())
    

            if quantity_str <= 0 or price_str <= 0:
                print("Lỗi: Số lượng phải > 0 và Đơn giá phải >= 0!")
            else:
                    
                cart_items.append([id_input, product_name, quantity_str, price_str])
                print(f"Đã thêm mới sản phẩm [{id_input} - {product_name}] vào giỏ hàng!")


    elif choice == '3':
        print('\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---')
        id_input = input('Nhập mã sản phẩm cần cập nhật: ').strip().upper()
        
        is_exist = False
        for item in cart_items:
            if item[0] == id_input:
                is_exist = True
                try:
                    quantity_new = int(input(f"Nhập số lượng mới cho '{item[1]}': "))
                   
                    if quantity_new <= 0:
                        print("Lỗi: Số lượng cập nhật phải lớn hơn 0!")
                    else:
                        item[2] = quantity_new
                        print(f"Cập nhật số lượng sản phẩm {id_input} thành công!")
                except ValueError:
                    print("Lỗi: Số lượng phải là một số nguyên hợp lệ!")
                break
                
    
        if not is_exist:
            print(" Mã sản phẩm không tồn tại trong giỏ hàng.")


    elif choice == '4':
        print('\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---')
        id_input = input('Nhập mã sản phẩm muốn xóa: ').strip().upper()
        
        is_exist = False
        for item in cart_items:
            if item[0] == id_input:
                is_exist = True
                confirm = input(f"Bạn có chắc chắn muốn xóa '{item[1]}' khỏi giỏ hàng? (y/n): ").strip().lower()
                if confirm == 'y':
                    cart_items.remove(item)
                    print(f" Đã xóa hoàn toàn sản phẩm {id_input} khỏi giỏ hàng.")
                else:
                    print("Oki, đã hủy thao tác xóa.")
                break
                
      
        if not is_exist:
            print(" Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == '5':
        print("\nTạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập một số từ 1 đến 5")