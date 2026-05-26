while True:
    print(f"{'=' * 55}")
    print(f"|{'HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK':^53}|")
    print(f"{'=' * 55}")

    print(f"| {'1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê':<52}|")
    print(f"| {'2. Chuẩn hóa tên Shop':<52}|")
    print(f"| {'3. Kiểm tra mã giảm giá hợp lệ':<52}|")
    print(f"| {'4. Tìm kiếm và thay thế từ khóa trong mô tả':<52}|")
    print(f"| {'5. Thoát chương trình':<52}|")

    print(f"{'=' * 55}")

    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    match choice:
        case 1:
            shop_name = input('Nhập tên shop: ')
            product_name = input('Nhập tên sản phẩm: ')
            description = input('Nhập mô tả sản phẩm: ')
            discount_code = input('Nhap ma giam gia: ')
            category = input('Danh mục sản phẩm: ')
            keywords = input('Nhập từ khóa tìm kiếm, ngăn cách nhau bởi dấu ,:')

            shop_name = shop_name.strip()
            product_name = product_name.strip().title()
            description = description.strip()
            category = category.strip().lower()

            keywords = keywords.strip().split(',')
            keword_list = ''

            for keword in keywords:
                keword_list += keword + ' '


            print('===== BÁO CÁO THỐNG KÊ ====')
            print('Tên shop:', shop_name)
            print('Tên sản phẩm:', product_name)
            print('Mô tả sản phẩm:', description)
            print('Độ dài mô tả sản phẩm:',len(description))
            print('Danh mục:',category)
            print('Danh sach tu khoa:', keword_list)
            print('So luong tu khoa tim kiem:',len(keywords))
            print('Mo ta san pham chu hoa:',description.upper())
            print('Mo ta san pham chu thuong:',description.lower())

        case 2:
            print('Ten shop ban dau:',shop_name)
            shop_name = shop_name.strip().lower()

            shop_name_format = shop_name.replace(' ', '-')

            print('Ten shop sau khi duoc chuan hoa:',shop_name_format)


        case 3:
            discount_code = discount_code.strip()
            if discount_code == '':
                print('Ma giam gia khong duoc de trong')
            elif ' ' in discount_code:
                print('Ma giam gia khong duoc chua khoang trang')
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print('Mã giảm giá phải có độ dài từ 6 đến 12 ký tự')
            elif not discount_code.upper():
                print('Ma giam gia phai viet hoa toan bo')
            elif not discount_code.isalnum():
                print('Ma giam gia chi duoc chua so hoac chu cai')
            elif discount_code.endswith('sale'):
                print('Ma giam gia phai ket thuc bang chu SALE')
            else:
                print('Ma giam gia hop le')

        case 4:

            keyword = input('Nhap tu khoa can tim kiem: ' )
            if keword in description:
                print('Mo ta hien tai:',description)
                new_word = input('Nhap tu khoa can thay the: ')

                description = description.replace(keword, new_word)

                print('Mo ta sau khi thay doi:',description)
                print('So lan xuat hien cua tu khoa:', description.count(keword))
            else:
                print('Khong tim thay tu khoa !')

        case 5:
            print('Bạn đã thoát khỏi chương trình !')
            break
        case _:
            print('Vui lòng chọn lại !')