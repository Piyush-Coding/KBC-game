question_list = [
    ["According to a popular Hindi saying, what does not grow on a tree?\n 1) Flowers\n 2) Leaves\n 3) Money (Paisa)\n 4) Fruits", 3],
    ["Who wrote India's National Anthem 'Jana Gana Mana'?\n 1) Bankim Chandra Chatterjee\n 2) Rabindranath Tagore\n 3) Sarojini Naidu\n 4) Muhammad Iqbal", 2],
    ["Which city is known as the Pink City of India?\n 1) Jodhpur\n 2) Jaipur\n 3) Udaipur\n 4) Bikaner", 2],
    ["Which of these is the name of a multi-course meal in Kashmiri cuisine?\n 1) Wazwan\n 2) Gushtaba\n 3) Yakhni\n 4) Rogan Josh", 1],
    ["The leading coffee-producing state of India is?\n 1) Andhra Pradesh\n 2) Kerala\n 3) Karnataka\n 4) Tamil Nadu", 3],
    ["In which city was the first pilot project of issuing photo identity cards for voters started in 1960?\n 1) Chennai\n 2) Mumbai\n 3) Kolkata\n 4) Delhi", 3],
    ["Among whom does the Indian constitution permit to take part in Parliament proceedings?\n 1) Solicitor General\n 2) Attorney General\n 3) Cabinet Secretary\n 4) Chief Justice", 2],
    ["Which king of the Visigoths demanded pepper as ransom to lift siege on Rome?\n 1) Ludovic\n 2) Aymeric\n 3) Alaric\n 4) Theodoric", 3],
    ["Who won the inaugural Durand Cup in 1888?\n 1) Highland Light Infantry\n 2) Royal Irish Rifles\n 3) Royal Scots Fusiliers\n 4) East York Regiment", 1],
    ["Which of these is not a state of India?\n 1) Goa\n 2) Vrindachal\n 3) Sikkim\n 4) Mizoram", 2]
]

levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000]

print("For choosing option, enter number 1-4 only.\n")

money = 0

for i in range(len(question_list)):
    question, answer = question_list[i]

    print(f"\nQuestion for Rs.{levels[i]}")
    print(question)

    user_answer = int(input("Enter your answer (1-4): "))

    if user_answer == answer:
        money = levels[i]
        print(f"Correct! You won Rs.{money}")
    else:
        print("Wrong answer! Game Over ❌")
        break

print(f"\nYour total winning amount is Rs.{money}")
