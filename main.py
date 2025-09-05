trivia = [
    ["what's your name?", "puru", "priya", "rahul", "shyam", "puru"],
    ["how old are you?", 12 , 15, 20, 25, 25],
    ["what's your favorite color?", "red", "blue", "green", "yellow", "blue"],
    ["what's your hobby?" , "reading", "gaming", "sports", "music", "gaming"],
    ["where do you live?", "city A", "city B", "city C", "city D", "city A"]
]

reward = [2000, 3000, 5000, 10000, 20000]
winning = 0

for i in range(len(trivia)):

    #question
    print(f'Your Question is:')
    print(f'{trivia[i][0]}\n')

    #options
    print(f'And your options are:\n')
    print(f'1. {trivia[i][1]}')
    print(f'2. {trivia[i][2]}')
    print(f'3. {trivia[i][3]}')
    print(f'4. {trivia[i][4]}\n')

    while True:
        try:
            # user input must be in while loops so if the input is invalid exception while repeat this tryblock
            #otherwise except will only show error
            reply = int(input("Enter your answer (1-4): "))
            if reply < 1 or reply > 4:
                print('❌ Please enter a valid option (1-4).\n')
                reply = int(input("Enter your answer (1-4): "))
            else:
                break
        except ValueError:
            print('⚠️ Invalid input. Please enter a number between 1 and 4.\n')

    answer = trivia[i][reply]
    correct_answer = trivia[i][5]

    if answer == correct_answer:
        print(f'✅ Your answer is correct! You have earned ₹{reward[i]}.\n')
        print("🎉--------------🎉\n")
        winning += reward[i]
    else:
        print(f'❌ Your answer is incorrect! The correct answer was: {correct_answer}')
        print('💔 Better luck next time!\n')
        break

print(f'🏁 Your total winnings: ₹{winning}')
print('🙏 Thank you for playing!')
