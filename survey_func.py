
"""
A module designed to handle operations such as creating, modifying, and analyzing a survey
"""

filename = "survey_questions.txt"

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
    _survey_questions = survey_questions

    if not _survey_questions:
        print("\nThere are currently no survey questions. Try creating a new survey")
    else:
        print("\nCurrent Survey Questions: ")
        for x in range(len(_survey_questions)):
            print(f"{x+1}. {_survey_questions[x]}")
        while True:
            try:
                print ("""
            1. Add Question
            2. Remove Question
            3. Modify a Question
            4. Exit 
            """)
                choice_modify = int(input("Enter (1, 2, 3): "))
                if 0 <choice_modify < 4:
                    print("Please enter a valid number of the question to modify.")
                    continue
                if choice_modify == 1:
                    add_question = input("\nEnter the new question: ")
                    _survey_questions.extend(add_question)
                elif choice_modify == 2:
                    for x in range(len(_survey_questions)):
                        print(f"{x + 1}. {_survey_questions[x]}")
                    remove_question = int(input("\nEnter the question to remove: "))
                    del _survey_questions[remove_question+-1]
                elif choice_modify == 3:
                    for x in range(len(_survey_questions)):
                        print(f"{x + 1}. {_survey_questions[x]}")
                    select = int(input("\nSelect no. of question to modify: "))
                    if select > len(_survey_questions) + 1 or select < 1:
                        print("Please enter a valid number of the question to modify.")
                        continue
                    new_question = input(f"\nEnter the new question for no. {select}: ")
                    if new_question:
                        _survey_questions[select-1] = new_question
                        create_survey(survey_questions)
                    else:
                        print("New question can't be empty'")
                        continue
                elif choice_modify == 0:
                    break

            except ValueError:
                print("Please enter an integer")
                continue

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
    answers = {}

    if not survey:
        print("\nThere are currently no questions to answer. Try creating a survey first")
    else:
        num_respondent = int(input("Enter a number of respondents: "))
        for i in range(num_respondent):
            x = 0
            while x < len(survey):
                list_val = []
                print(f"\nQuestion {x+1}: {survey[x]}")
                try:
                    """
                    This table is interchangeable using existing tabulate nodules
                    """
                    print ("""
                    -------------------------------------------------------------------------------
                    choice      1             2              3               4           5
                    response    Strongly      Disagree       Neutral         Agree       Strongly
                                DisAgree                                                 Agree    
                    -------------------------------------------------------------------------------
                    """)
                    question_answer = int(input(f"Enter Answer for respondent {i+1} (1,2,3,4,5): "))
                    if question_answer > 5 or question_answer <1:
                        print("Please enter an integer between 1 and 5")
                        continue
                    list_val.append(question_answer)
                    answers[survey[x]] = list_val
                    x += 1
                except ValueError:
                    print("Please enter an integer between 1 and 5")
                    continue

    return answers

def display_responses(answers):
    """
    Checks if the survey has been answered and if so, prints it
    """
    if not answers:
        print("\nThere are currently no answers for the survey questions.")
    else:
        print("\n" + "="*5 + "Survey Answers" + "="*5)
        n = 1
        for question, answer in answers.items():
            print(f"\n{n}. {question}")
            print (f"Data points: |", end= " ")
            for k in answer:
                print (f"{k} | ", end = " ")
            n +=1

def analyze_results (answers):
    """
    Analyzes the results of the survey and returns the interpretation based on the Likert Scale
    """
    ques_mean = {}
    list_val = []

    for values in answers.values():
        for k in values:
            list_val.append(k)

    for key, values in answers.items():
        _mean = sum(values)/len(values)
        ques_mean[key] = _mean

    try:

        _mean = sum(list_val)/len(list_val)
        print("""
                        --------------------------------------------------------------------------------
                        Mean Range  1.00 - 1.80   1.81 - 2.60    2.61 - 3.40     3.41-4.20   4.21 - 5.00
                        response    Strongly      Disagree       Neutral         Agree       Strongly
                                    DisAgree                                                 Agree    
                        --------------------------------------------------------------------------------
                        """)
        for key, value in ques_mean.items():
            print (f"Question: {key} has a mean of {value}")
        if 1<=_mean <=1.8:
            return f"\nMean: {_mean} \nInterpretations: Strongly Disagree"
        elif 1.81<=_mean <=2.60:
            return f"\nMean: {_mean} \nInterpretations: Disagree"
        elif 2.61<=_mean <=3.40:
            return f"\nMean: {_mean} \nInterpretations: Neutral"
        elif 3.41<=_mean <=4.20:
            return f"\nMean: {_mean} \nInterpretations: Agree"
        elif 4.21<=_mean <=5.00:
            return f"\nMean: {_mean} \nInterpretations: Strongly Agree"



    except ZeroDivisionError:
        print ("There are currently no answers for the survey questions.")


