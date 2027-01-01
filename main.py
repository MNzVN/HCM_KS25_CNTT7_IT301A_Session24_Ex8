"""Chương trình menu dòng lệnh tìm thời lượng xem phổ biến nhất trên VieON. Chạy: python main.py"""
from muc_pho_bien import make_minutes, parse_number, choose, property_check, benchmark

NAMES = {"1": "giải pháp 1", "2": "giải pháp 2", "3": "bản nháp"}


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIEON - THỜI LƯỢNG XEM PHỔ BIẾN NHẤT =====")
    print("1. Xem các lượt xem")
    print("2. Chọn giải pháp")
    print("3. Tìm thời lượng phổ biến nhất")
    print("4. Thêm lượt xem")
    print("5. Kiểm chứng theo tính chất")
    print("6. Đo so sánh hai giải pháp")
    print("7. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    minutes = make_minutes()
    solution_key = "2"
    solution = choose(solution_key)
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-7): ").strip()
        if choice == "1":
            print("Số phút đã xem: " + ", ".join(str(value) for value in minutes))
            print("Có %d lượt xem" % len(minutes))
        elif choice == "2":
            try:
                key = input("Giải pháp (1, 2 hoặc 3): ").strip()
                solution = choose(key)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            solution_key = key
            print("Đang dùng " + NAMES[solution_key])
        elif choice == "3":
            answer = solution(minutes)
            if answer is None:
                print("Chưa có lượt xem nào")
            else:
                count = 0
                for value in minutes:
                    if value == answer:
                        count += 1
                print("Phổ biến nhất: %d phút, %d lượt (%s)" %
                      (answer, count, NAMES[solution_key]))
        elif choice == "4":
            try:
                minute = parse_number(input("Số phút: "), 1, 45, "Số phút")
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            minutes.append(minute)
            print("Đã thêm lượt xem thứ %d: %d phút" % (len(minutes), minute))
        elif choice == "5":
            try:
                seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
                rounds = parse_number(input("Số bộ: "), 1, 5000, "Số bộ")
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            count, first_case, case_violations = property_check(solution, seed, rounds)
            if count == 0:
                print("Hạt giống %d: %s đạt mọi tính chất trên %d bộ" %
                      (seed, NAMES[solution_key], rounds))
            else:
                print("Hạt giống %d: %s vi phạm ở %d/%d bộ, bộ đầu tiên %s: %s" %
                      (seed, NAMES[solution_key], count, rounds, first_case,
                       ", ".join(case_violations)))
        elif choice == "6":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, v1, v2 in benchmark():
                print("n=%d | %.1f | %.2f" % (size, v1, v2))
        elif choice == "7":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")


if __name__ == "__main__":
    main()
