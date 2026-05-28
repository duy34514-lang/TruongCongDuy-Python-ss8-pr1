description_video = ""
hashtags = []

while True:

    print("""
========== MENU ==========

HỆ THÔNG QUAN LÝ NỘI DUNG TIKTOK

1. Nhập và phân tch thông tin video
2. Chuân hóa tên tài khoản
3. Kiem tra tính hợp lệ của hashtag
4. Tìm kiem va thay the từ khoa trong mô tả
5. Thoat chương trình

""")

    choice = input("> Mời bạn chọn chức năng (1-5): ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue
    if choice == 1:

        print("\n===== nhập thông tin video =====")
        account_name = input(
            "Nhập tên tài khoản: "
        )
        video_title = input(
            "Nhập tiêu đề video: "
        )
        description_video = input(
            "Nhập mô tả video: "
        )
        hashtag_input = input(
            "Nhập danh sách hashtag: "
        )
        if account_name.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue
        if description_video.strip() == "":
            print("Mô tả video không được rỗng")
            continue
        account_name_clean = account_name.strip()
        video_title_clean = (
            video_title.strip().title()
        )
        description_clean = (
            description_video.strip()
        )
        hashtag_list = []
        for item in hashtag_input.split(","):
            item = item.strip()

            if item != "":
                hashtag_list.append(item)
        hashtags = hashtag_list
        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print(
            "Tên tài khoản:",
            account_name_clean
        )

        print(
            "Tiêu đề video:",
            video_title_clean
        )

        print(
            "Mô tả video:",
            description_clean
        )

        print(
            "Độ dài mô tả:",
            len(description_clean)
        )

        print(
            "Số lượng từ:",
            len(description_clean.split())
        )

        print(
            "Danh sách hashtag:",
            hashtags
        )

        print(
            "Số lượng hashtag:",
            len(hashtags)
        )

        print("\nMô tả chữ thường:")
        print(description_clean.lower())
        print("\nMô tả chữ hoa:")
        print(description_clean.upper())

    elif choice == 2:
        account_name = input(
            "Nhập tên tài khoản: "
        )
        if account_name.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue
        original_name = account_name
        normalized_name = (
            account_name.strip().lower()
        )
        if not normalized_name.startswith("@"):
            normalized_name = (
                "@" + normalized_name
            )
        print(
            "Tên tài khoản ban đầu:",
            original_name
        )

        print(
            "Tên tài khoản chuẩn hóa:",
            normalized_name
        )
    elif choice == 3:
        print("\n===== kiểm tra hastag =====")

        hashtag = input(
            "Nhập hashtag: "
        ).strip()
        if hashtag == "":
            print("Hashtag không được rỗng")
        elif not hashtag.startswith("#"):
            print(
                "Hashtag phải bắt đầu bằng #"
            )
        elif " " in hashtag:
            print(
                "Hashtag không được chứa khoảng trắng"
            )

        elif len(hashtag) < 2:
            print(
                "Hashtag phải có ít nhất 2 ký tự"
            )
        else:
            valid = True
            for char in hashtag[1:]:

                if (
                    not char.isalnum() and char != "_"
                ):
                    valid = False
                    break
            if not valid:
                print(
                    "Hashtag chỉ được chứa chữ cái, "
                    "chữ số hoặc dấu gạch dưới"
                )
            else:
                print("Hashtag hợp lệ")

                hashtags.append(hashtag)

                print(
                    "Danh sách hashtag hiện tại:"
                )

                print(hashtags)
    elif choice == 4:
        if description_video.strip() == "":
            print(
                "Chưa có mô tả video để tìm kiếm"
            )
            continue
        find_keyword = input(
            "Nhập từ khóa cần tìm: "
        ).strip()
        replace_keyword = input(
            "Nhập từ khóa thay thế: "
        ).strip()
        count_keyword = (
            description_video.count(
                find_keyword
            )
        )

        if count_keyword > 0:

            new_description = (
                description_video.replace(
                    find_keyword,
                    replace_keyword
                )
            )

            print(
                "Số lần xuất hiện:",
                count_keyword
            )

            print(
                "Mô tả sau khi thay thế:"
            )

            print(new_description)

        else:
            print(
                "Không tìm thấy từ khóa"
            )
    elif choice == 5:

        print("Thoát chương trình")
        break
