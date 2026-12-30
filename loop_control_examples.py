print("--- SỬ DỤNG BREAK ---")

for i in range(1, 11):
    if i % 3 == 0:
        print(f"Số {i} chia hết cho 7. Thoát vòng lặp.")
        break  # Dừng ngay vòng lặp

    print(i)

print("\n--- SỬ DỤNG CONTINUE ---")

for i in range(1, 11):
    if i % 3 == 0:
        print(f"Bỏ qua số {i} (chia hết cho 3).")
        continue  # Bỏ qua phần còn lại của lần lặp này, chuyển sang lần lặp kế tiếp

    print(i)