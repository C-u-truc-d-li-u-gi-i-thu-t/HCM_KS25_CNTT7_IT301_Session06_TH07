"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            text = input("Mã người dùng: ")
            try:
                user_id = add_turn(turns, text)
                print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            method = input("Chọn giải pháp: ").strip()
            if method not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            players = unique_v1(turns) if method == "1" else unique_v2(turns)
            first_players = ", ".join(f"{user_id:06d}" for user_id in players[:10])
            print(f"{len(players)} người chơi: {first_players}")
        elif choice == "3":
            text = input("Mã người dùng: ")
            try:
                user_id = int(text.strip())
                if not 0 <= user_id <= 999999:
                    raise ValueError
                print(f"{user_id:06d} đã lắc {count_turns(turns, user_id)} lượt.")
            except ValueError:
                print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, v1_ms, v2_ms in benchmark(SIZES):
                print(f"{n} | {v1_ms:.1f} | {v2_ms:.1f}")
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
