#store the questions in a variable named questions
questions = ["What should you do before trusting AI information?", "What should you avoid sharing with an AI chatbot?",
    "What does it mean when AI hallucinates?"]
#store the multiple choices for the questions
choices = ["A. trust AI", "B. verify wih reliable sources", "C. share without checking"], ["A. A general homework question",
     "B. A public article title",
     "C. Passwords or private personal information"], ["A. AI produces incorrect or made-up information",
     "B. AI always verifies facts",
     "C. AI asks a person for help"]
#store the correct answer
correct_answers = ["B", "C", "A"]
#store the feedback to show when the user answers incorrectly
feed_back = ["AI can make mistakes, so information should be verified using reliable sources."]

#1st function asks the user the questions and asks for an input
def ask_question(questions, choices):
    index = 0
    print(questions[index])
    #the code below is used to go over and print every choices of the questions
    for choice in choices:
        print(choice)
    #asks the user to choose an answer
    user_answer = input("Enter A, B, or C: ").upper()
    return user_answer
    index = index + 1

#the second function checks whether the users answer is correct or not
def check_answer(user_answer, correct_answer):
    if user_answer == correct_answer:
        return True
    else:
        return False

#In the thrid function we call the first and second functions and track the correct answers
def run_quiz(questions):
    score = 0
    index = 0
    for question in questions:
        user_answer = ask_question(questions, choices[index])
        is_correct = check_answer(user_answer, correct_answers[index])

#now we check if the answer is correct and if it is we track the correct answer
        if is_correct:
            score = score + 1
            print("correct")
        else:
            print("inccorect")
            print(feed_back[0])
    return score
    index += 1


def show_final_score(score, total):
    print(f"your final score is{score}/{total}")

#call the third function
score = run_quiz(questions)
#this calls the last function, the len is used to count the total number of questions and assing it to the parameter total
show_final_score(score, len(questions))


