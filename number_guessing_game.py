import random  # Module để tạo số ngẫu nhiên

print("--- TRÒ CHƠI ĐOÁN SỐ ---")

secret_number = 7
guess_count = 0

print("Tôi đang nghĩ một số từ 1 đến 20. Hãy thử đoán xem!")

while True:  # Vòng lặp vô hạn, sẽ thoát bằng break
    try:
        guess_str = input("Nhập số bạn đoán: ")
        guess = int(guess_str)
        guess_count += 1

        if guess < secret_number:
            print("Quá nhỏ! Thử lại.")

        elif guess > secret_number:
            print("Quá lớn! Thử lại.")

        else:
            print(f"Chúc mừng! Bạn đã đoán đúng số bí mật {secret_number} sau {guess_count} lần đoán.")
            break  # Thoát vòng lặp khi đoán đúng

    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")
        