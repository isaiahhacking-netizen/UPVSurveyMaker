
"""
A module designed to handle operations such as creating, modifying, and analyzing a survey
"""

filename = "survey_questions.txt"
answers = {}

def check_input(prompt, min=None, max=None):
    """
    Checks whether the input is an integer and, if specified,
    whether it is within the given minimum and maximum.
    """
    while True:
        try:
            value = int(input(prompt))
            if min is not None and value < min:
                print(f"Please enter an integer greater than or equal to {min}.")
                continue

            if max is not None and value > max:
                print(f"Please enter an integer less than or equal to {max}.")
                continue
            return value

        except ValueError:
            print("Please enter a valid integer.")


def load_questions():
    """
    Tries to load the survey_questions.txt and returns a list of the questions
    """

    try:
        with open(filename, "r") as file:
            questions = file.read().splitlines()
        if not questions:
            return []
        else:
            return questions

    except FileNotFoundError:
        return []

def modify_questions(survey_questions):
    """
    Tries to check if there are existing survey questions and displays them if there is and gives the user a choice to choose a question and modify it
    """

    if not survey_questions:
        print("\nThere are currently no survey questions. Try creating a new survey")
        return

    while True:
        print()
        n = 0
        for question in survey_questions:
            print(f'Question {n + 1}: {question}')
            n += 1

        print ("""
    1. Add Question
    2. Remove Question
    3. Modify a Question
    0. Exit 
    """)
        choice_modify = check_input("Enter (0-3): ",0,3)
        if choice_modify == 1:

            add_question = input("\nEnter the new question or 0 to exit: ")
            if add_question == "0":
                break
            if add_question:
                survey_questions.append(add_question)
                create_survey(survey_questions)
            else:
                print("Question can't be empty!")
            answers.clear()

        elif choice_modify == 2:
            remove_question = check_input("\nEnter the question to remove or 0 to exit: ",0,len(survey_questions))

            if remove_question == 0:
                break
            del survey_questions[remove_question-1]
            create_survey(survey_questions)
            answers.clear()

        elif choice_modify == 3:
            select = check_input("\nSelect no. of question to modify or 0 to exit: ",0,len(survey_questions))
            if select == 0:
                break
            new_question = input(f"\nEnter the new question for no. {select}: ")

            if new_question:
                survey_questions[select-1] = new_question
                create_survey(survey_questions)
            else:
                print("New question can't be empty'")
                continue
            answers.clear()

        elif choice_modify == 0:
            break

def create_survey(survey_questions):
    """
    Takes the survey questions and creates a file named survey_questions.txt
    and then adds the contents of the survey to the file
    """
    with open(filename,"w") as file:
        for line in survey_questions:
            file.write(line + "\n")

def answer_survey(survey):
    """
    Allows the user to answer every question in the survey and returns a dictionary
    """
    if not survey:
        print("\nThere are currently no questions to answer. Try creating a survey first")
        return None
    num_respondent = check_input("Enter a number of respondents or 0 to exit: ",0)
    if num_respondent == 0:
        return None
    for i in range(num_respondent):
        x = 0
        print("""\n
        -------------------------------------------------------------------------------
        choice      1             2              3               4           5
        response    Strongly      Disagree       Neutral         Agree       Strongly
                    Disagree                                                 Agree    
        -------------------------------------------------------------------------------
                            """)
        print(f'\n\t\tRespondent Count: {i + 1}')

        while x < len(survey):
            list_val = []
            print(f"\nQuestion {x + 1}: {survey[x]}")

            question_answer = check_input(f"Enter Answer for respondent {i + 1} (1,2,3,4,5): ", 1, 5)

            list_val.append(question_answer)
            if survey[x] in answers:
                answers[survey[x]] += list_val
            else:
                answers[survey[x]] = list_val
            x += 1

def display_responses(key_answer = None):
    """
    Checks if the survey has been answered and if so, prints it
    """
    if not answers:
        print("\nThere are currently no answers for the survey questions.")
        return

    n = 0
    print('\n\t\t\t\tRespondent\'s Answers')
    for key, values in answers.items():
        print(f'Question {n + 1}: ', end="")
        for value in values:
            print(f'  {value}  |', end="  ")
        if key_answer:
            print(f'  Mean: {key_answer[key]}')
        n += 1
        print()

def analyze_results ():
    """
    Analyzes the results of the survey and returns the interpretation based on the Likert Scale
    """
    if not answers:
        print("\nThere are currently no results to analyze.")
        return None

    ques_mean = {}
    list_val = []


    for values in answers.values():
        for k in values:
            list_val.append(k)

    for key, values in answers.items():
        _mean = round(sum(values)/len(values), 2)
        ques_mean[key] = _mean

    _mean = round(sum(list_val) / len(list_val), 2)
    print("""
                    --------------------------------------------------------------------------------
                    Mean Range  1.00 - 1.80   1.81 - 2.60    2.61 - 3.40     3.41-4.20   4.21 - 5.00
                    response    Strongly      Disagree       Neutral         Agree       Strongly
                                Disagree                                                 Agree    
                    --------------------------------------------------------------------------------
                    """)
    display_responses(ques_mean)
    if 1.00<=_mean <=1.80:
        print (f"\nOverall Mean: {_mean} \nOverall Interpretations: Strongly Disagree")
    elif 1.81<=_mean <=2.60:
        print (f"\nOverall Mean: {_mean} \nOverall Interpretations: Disagree")
    elif 2.61<=_mean <=3.40:
        print (f"\nOverall Mean: {_mean} \nOverall Interpretations: Neutral")
    elif 3.41<=_mean <=4.20:
        print (f"\nOverall Mean: {_mean} \nOverall Interpretations: Agree")
    elif 4.21<=_mean <=5.00:
        print (f"\nOverall Mean: {_mean} \nOverall Interpretations: Strongly Agree")

    user_exit = check_input("\nEnter 0 to Continue: ",0, 0)
    if user_exit == 1:
        return None
