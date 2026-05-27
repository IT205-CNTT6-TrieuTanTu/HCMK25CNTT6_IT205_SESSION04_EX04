CHANCE = 5
win_num = 55

for i in range(1,CHANCE + 1) :
    your_guess = int(input(f"Lượt đoán {i}: "))
    if your_guess > win_num :
        print("Số của bạn lớn hơn số may mắn!")
    elif your_guess < win_num :
        print("Số của bạn nhỏ hơn số may mắn!")
    else :
        print("Chúc mừng bạn đã đoán chính xác số may mắn")
        break
    if i == CHANCE :
        print("Bạn đã hết lượt đoán")
        break