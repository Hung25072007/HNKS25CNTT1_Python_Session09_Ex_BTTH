branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True:

    print("\n" + "=" * 65)
    print("        HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS")
    print("=" * 65)

    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh cao nhất / thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")

    print("=" * 65)

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if not choice.isdigit():
        print("\n[LỖI] Vui lòng nhập số từ 1 đến 4!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 4:
        print("\n[LỖI] Vui lòng nhập số từ 1 đến 4!")
        continue
    if choice == 1:

        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")

        print(
            f"{'Tên Cơ Sở':30} | "
            f"{'Doanh Thu':12} | "
            f"{'Trạng Thái'}"
        )

        print("-" * 65)

        for i in range(len(branch_names)):

            status = (
                "Đạt"
                if target_achieved[i]
                else "Không Đạt"
            )

            print(
                f"{branch_names[i]:30} | "
                f"{daily_revenues[i]:12} | "
                f"{status}"
            )

        print("-" * 65)

        total_revenue = sum(daily_revenues)

        print(
            f"=> TỔNG DOANH THU TOÀN VÙNG: "
            f"{total_revenue} VND"
        )
    elif choice == 2:

        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\n===== THỐNG KÊ DOANH THU =====")
        print(f"\nChi nhánh doanh thu CAO NHẤT:")
        print(f"- Tên chi nhánh: {branch_names[max_index]}")
        print(f"- Doanh thu: {max_revenue:,} VNĐ")
        print(f"\nChi nhánh doanh thu THẤP NHẤT:")
        print(f"- Tên chi nhánh: {branch_names[min_index]}")
        print(f"- Doanh thu: {min_revenue:,} VNĐ")
    elif choice == 3:

        failed_branches = []

        for index, value in enumerate(target_achieved):

            if value == False:
                failed_branches.append(
                    branch_names[index]
                )

        print(
            "\n===== DANH SÁCH CHI NHÁNH KHÔNG ĐẠT ====="
        )

        if len(failed_branches) == 0:
            print("Tất cả chi nhánh đều đạt chỉ tiêu.")

        else:
            for branch in failed_branches:
                print(f"- {branch}")

    elif choice == 4:
        print(
            "\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break