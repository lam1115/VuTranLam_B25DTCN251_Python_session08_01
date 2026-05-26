video_description = ""
hashtag_list = ""

while True:
    print(f"""
+================================================+
|         HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK       |
+================================================+
| 1. Nhập và phân tích thông tin video           |
| 2. Chuẩn hóa tên tài khoản                     |
| 3. Kiểm tra tính hợp lệ của hashtag            |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả    |
| 5. Thoát chương trình                          |
+================================================+
""")

    choice = input("Mời bạn chọn chức năng (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    match choice:
        case 1:
            username = input("Nhập tên tài khoản: ").strip()
            if username == "":
                print("Tên tài khoản không được rỗng")
                continue
            title = input("Nhập tiêu đề video: ").strip().title()
            video_description = input("Nhập mô tả video: ").strip()
            if video_description == "":
                print("Mô tả video không được rỗng")
                continue
            hashtag_list = input("Nhập danh sách hashtag, cách nhau bởi dấu phẩy: ")
            hashtag_list = hashtag_list.strip()
            hashtag_count = 0
            if hashtag_list != "":
                hashtag_count = len(hashtag_list.split(","))
            word_count = len(video_description.split())
            description_length = len(video_description)
            print(f"""
========== THỐNG KÊ VIDEO ==========
Tên tài khoản: {username}
Tiêu đề chuẩn hóa: {title}
Mô tả: {video_description}
Độ dài mô tả: {description_length}
Số lượng từ: {word_count}
Danh sách hashtag: {hashtag_list}
Số lượng hashtag: {hashtag_count}
Mô tả chữ thường:
{video_description.lower()}
Mô tả chữ hoa:
{video_description.upper()}
""")
        case 2:
            username = input("Nhập tên tài khoản: ")
            username = username.strip().lower()
            if username == "":
                print("Tên tài khoản không được rỗng")
                continue
            if not username.startswith("@"):
                username = "@" + username
            print(f"""
Tên tài khoản chuẩn hóa:
{username}
""")
        case 3:
            hashtag = input("Nhập hashtag: ").strip()
            if hashtag == "":
                print("Hashtag không được rỗng")
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif not hashtag[1:].replace("_", "").isalnum():
                print("Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới")
            else:
                print("Hashtag hợp lệ")
                if hashtag_list == "":
                    hashtag_list = hashtag
                else:
                    hashtag_list += "," + hashtag

                print(f"Danh sách hashtag hiện tại:")
                print(hashtag_list)
        case 4:
            if video_description == "":
                print("Chưa có mô tả video để xử lý")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")
            if find_keyword in video_description:
                count_keyword = video_description.count(find_keyword)
                video_description = video_description.replace(
                    find_keyword, replace_keyword
                )
                print(f"""
Mô tả sau khi thay thế:
{video_description}

Số lần xuất hiện:
{count_keyword}
""")

            else:
                print("Không tìm thấy từ khóa trong mô tả")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
