questions=("How many elements in periodic table?: ",
           "Which animal lays the largest egg?: ",
           "What is the most abundant gas in the earth?: ",
           "How many bones in our body?: ",
           "Which planet in the solar system is the farest?: ")
options=(("A. 116","B. 117","C. 118","D. 119"),
        ("A. Whale","B. Crocodile","C. Elephant","D. Ostrich"),
        ("A. Nitrogen","B. Oxygen","C. Carbon_Dioxide","D. Hydrogen"),
        ("A. 206","B. 207","C. 208","D. 209"),
        ("A. Mercury","B. ploto","C. Earth","D. Mars"))
answer=("C","D","A","A","B")
guesses=[]
questionNum=0
score=0
for question in questions:
    print("-------------------")
    print(question)
    for option in options[questionNum]:
        print(option)

    guess=input("enter (A/B/C/D):").upper()
    guesses.append(guess)
    if guess==answer[questionNum]:
        score+=1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answer[questionNum]} is the correct answer!")
    questionNum+=1

print("--------------------------------")
print("         YOUR ANSWER IS :        ",guesses)
print("         THE CORRECT ANSWER IS : ",answer)
scor=int((score/questionNum)*100) #len(questions)==questionNum
print("         YOUR SCORE IS : ",scor,"%")
print("--------------------------------")