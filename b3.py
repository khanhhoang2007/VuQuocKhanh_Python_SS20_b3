import logging

# ================= LOGGING CONFIG =================
logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# ================= DATA =================
matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]


# ================= HELPER FUNCTIONS =================
def find_match(match_list, match_id):
    for match in match_list:
        if match.get("match_id") == match_id:
            return match
    return None


def determine_winner(match):
    if match.get("status") == "Pending":
        return "Not Started"

    score_a = match.get("score_a", 0)
    score_b = match.get("score_b", 0)

    if score_a > score_b:
        return match.get("team_a")
    if score_b > score_a:
        return match.get("team_b")
    return "Draw"


# ================= FUNCTION 1 =================
def display_matches(match_list):
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("Mã trận   | Đội A   | Đội B   | Tỷ số | Trạng thái")
    print("-" * 55)

    for match in match_list:
        try:
            print(
                f"{match['match_id']}       | "
                f"{match['team_a']}      | "
                f"{match['team_b']}      | "
                f"{match['score_a']}-{match['score_b']}   | "
                f"{match['status']}"
            )
        except KeyError as e:
            logging.warning(f"Missing key in match data: {e}")

    logging.info("User viewed the match list.")


# ================= FUNCTION 2 =================
def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    if find_match(match_list, match_id):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(f"Match ID {match_id} already exists.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }

    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


# ================= FUNCTION 3 =================
def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = find_match(match_list, match_id)

    if not match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"Trận đấu: {match['team_a']} vs {match['team_b']} ({match['status']})")

    while True:
        try:
            score_a = int(input("Nhập điểm Đội A: "))
            if score_a < 0:
                raise ValueError("Negative score")

            score_b = int(input("Nhập điểm Đội B: "))
            if score_b < 0:
                raise ValueError("Negative score")

            break

        except ValueError as e:
            print("Điểm số phải là số nguyên >= 0. Vui lòng nhập lại.")
            logging.error(f"Invalid score input: {e}")

    if score_a == 0 and score_b == 0:
        confirm = (
            input("Trọng tài xác nhận trận đã hoàn thành không? (y/n): ")
            .strip()
            .lower()
        )
        if confirm == "y":
            match["status"] = "Completed"
        else:
            match["status"] = "Pending"
    else:
        match["status"] = "Completed"

    match["score_a"] = score_a
    match["score_b"] = score_b

    print(f"Thành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


# ================= FUNCTION 4 =================
def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed = 0

    for match in match_list:
        try:
            if match.get("status") != "Completed":
                continue

            winner = determine_winner(match)

            print(
                f"{match['match_id']}: "
                f"{match['team_a']} {match['score_a']}-"
                f"{match['score_b']} {match['team_b']} | "
                f"Kết quả: {winner}"
            )

            completed += 1

        except KeyError as e:
            logging.warning(f"Missing key in report generation: {e}")

    print(f"\nTổng số trận đã hoàn thành: {completed}")
    logging.info("User generated tournament report.")


# ================= MENU =================
def menu():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_matches(matches)

        elif choice == "2":
            add_match(matches)

        elif choice == "3":
            update_score(matches)

        elif choice == "4":
            generate_report(matches)

        elif choice == "5":
            logging.info("System shutdown by user.")
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")


if __name__ == "__main__":
    menu()
