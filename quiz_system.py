
# ==========================================
# QUIZ AND EXAMINATION SYSTEM
# ==========================================
import random
# ------------------------------------------
# Function to Load Questions (Tuples)
# ------------------------------------------
def load_questions():

    questions = [
        ("Which data type is immutable in Python?",
         "List", "Dictionary", "Tuple", "Set", "C"),

        ("Which keyword is used to create a function?",
         "define", "function", "def", "fun", "C"),

        ("Which symbol is used for comments?",
         "//", "#", "/*", "@", "B"),

        ("Which function is used to take input?",
         "print()", "scan()", "input()", "read()", "C"),

        ("Which loop is used when number of iterations is known?",
         "while", "for", "do while", "none", "B"),

        ("Which collection stores key-value pairs?",
         "List", "Tuple", "Dictionary", "Set", "C"),

        ("Which operator is used for exponent?",
         "^", "**", "%", "//", "B"),

        ("Which keyword is used for conditions?",
         "for", "while", "if", "def", "C"),

        ("Which function returns length?",
         "count()", "size()", "length()", "len()", "D"),

        ("Which data type stores True or False?",
         "int", "float", "bool", "str", "C")
    ]

    return questions


# ------------------------------------------
# Function to Display Question
# ------------------------------------------
def display_question(q_no, q):

    print("\nQ", q_no, ":", q[0])
    print("A.", q[1])
    print("B.", q[2])
    print("C.", q[3])
    print("D.", q[4])


# ------------------------------------------
# Function to Get Valid Answer
# ------------------------------------------
def get_answer():

    while True:

        try:
            answer = input(
                "Your Answer (A/B/C/D) : "
            ).upper().strip()

            if answer not in ["A", "B", "C", "D"]:
                raise ValueError

            return answer

        except ValueError:
            print("Invalid Option! Enter A, B, C or D.")


# ------------------------------------------
# Function to Calculate Grade
# ------------------------------------------
def calculate_grade(percent):

    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "B+"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    else:
        return "Fail"


# ------------------------------------------
# Function to Show Wrong Answers
# ------------------------------------------
def show_wrong_answers(wrong_answers):

    if len(wrong_answers) == 0:
        print("\nExcellent! No wrong answers.")
        return

    print("\n====== WRONG ANSWERS ======")

    for q, ans in wrong_answers:
        print("Question :", q)
        print("Correct Answer :", ans)
        print()


# ------------------------------------------
# Function to Show Result Report
# ------------------------------------------
def show_report(result):

    print("\n====== RESULT REPORT ======")
    print("Name :", result["name"])
    print(
        "Score :",
        result["score"],
        "/",
        result["total"]
    )
    print(
        "Percent :",
        f"{result['percentage']:.2f}%"
    )
    print("Grade :", result["grade"])
    print("Result :", result["status"])


# ==========================================
# MAIN PROGRAM
# ==========================================

print("===== PYTHON QUIZ SYSTEM =====")

name = input("Enter Student Name : ")
roll = input("Enter Roll Number : ")

questions = load_questions()

# Shuffle questions randomly
random.shuffle(questions)

# Initialize score and wrong answer list
score = 0
wrong_answers = []

# Set to avoid duplicate questions
asked_questions = set()

print("\n====== QUESTION BANK ======")

q_no = 1

# ------------------------------------------
# Quiz Start
# ------------------------------------------
for q in questions:

    question = q[0]

    if question in asked_questions:
        continue

    asked_questions.add(question)

    display_question(q_no, q)

    answer = get_answer()

    correct = q[5]

    if answer == correct:
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect!")
        wrong_answers.append(
            (q[0], correct)
        )

    q_no += 1


# ------------------------------------------
# Calculate Percentage and Grade
# ------------------------------------------
total_questions = len(questions)

percentage = (
    score / total_questions
) * 100

grade = calculate_grade(percentage)

if percentage >= 50:
    status = "PASS"
else:
    status = "FAIL"


# ------------------------------------------
# Dictionary to Store Student Result
# ------------------------------------------
student_result = {
    "name": name,
    "roll": roll,
    "score": score,
    "total": total_questions,
    "percentage": percentage,
    "grade": grade,
    "status": status
}


# ------------------------------------------
# Display Result Report
# ------------------------------------------
show_report(student_result)

# Display Wrong Answers
show_wrong_answers(wrong_answers)


# ------------------------------------------
# Save Score in File
# ------------------------------------------
file = open("highscore.txt", "a")

file.write(
    f"{name} | "
    f"Roll:{roll} | "
    f"Score:{score}/{total_questions} | "
    f"Grade:{grade}\n"
)

file.close()

print("\nScore saved in highscore.txt")
print("Thank You!")

