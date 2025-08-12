# Welcome message for the quiz
print("Welcome to the Pub Quiz!")

# List of questions, options, and answers
quiz_questions = [
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Earth", "B) Mars", "C) Jupiter", "D) Venus"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["A) Charles Dickens", "B) J.K. Rowling", "C) William Shakespeare", "D) Mark Twain"],
        "answer": "C"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["A) H2O", "B) O2", "C) CO2", "D) NaCl"],
        "answer": "A"
    },
    {
        "question": "Which country is known as the Land of the Rising Sun?",
        "options": ["A) China", "B) Japan", "C) South Korea", "D) Thailand"],
        "answer": "B"
    }
]

# Initialize the score
score = 0

# Loop through each question
for question in quiz_questions:
    # Display the question and options
    print("\n" + question["question"])
    for option in question["options"]:
        print(option)
    
    # Get the user's answer
    user_answer = input("Your answer (A, B, C, D): ").strip().upper() # Ensuring the input is uppercase for comparison
    
    # Check if the answer is correct
    if user_answer == question["answer"]:
        print("Correct!")
        score += 1  # Increment the score for a correct answer
    else:
        print(f"Wrong! The correct answer was {question['answer']}.")

# Display the final score
print("\nThanks for playing the Pub Quiz!")
print(f"Your final score is: {score}/{len(quiz_questions)}")