
"""
A module designed to handle operations such as creating, modifying, and analyzing a survey
"""

filename = "survey_questions.txt"
answers = {}            # question and with value as a list of answer

# error catching for minimum and maximum value
def check_input(prompt, minimum=None, maximum=None):
    """
    Checks whether the input is an integer and, if specified,
    whether it is within the given minimum and maximum.
    """
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Please enter an integer greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Please enter an integer less than or equal to {maximum}.")
                continue
            return value

        except ValueError:
            print("Please enter a valid integer.")


def load_questions():
    """
    Tries to load the survey_questions.txt and returns a list of the questions
    """
    #pre padelete nalng if makita mo to pre pero ginanto ko nlng para mabilis maintindihan
    #tas binago ko to kasi yung empty string sa isang line pwede siya maging question.
    #ikaw bahala pre if i-list comprehenstion mo pa

    questions = []
    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                if line:             #skip blank lines
                    questions.append(line)
        return questions
    except FileNotFoundError:
        return []
def display_questions(survey_questions):
    """
    Loops through the survey questions and prints them
    """
    n=0
    for question in survey_questions:
        print(f'Question {n + 1}: {question}')
        n += 1

def modify_questions(survey_questions):
    """
    Tries to check if there are existing survey questions and displays them if there is and gives the user a choice to choose a question and modify it
    """
    #checks if parameter has elements
    if not survey_questions:
        print("\nThere are currently no survey questions. Try creating a new survey")
        return

    # loops for modify menu to allow user to repeatedly modify question and returns to the main menu
    while True:
        print()
        display_questions(survey_questions)

        print ("""
    1. Add Question
    2. Remove Question
    3. Modify a Question
    0. Return to previous menu
    """)
        choice_modify = check_input("Enter (0-3): ",0,3)
        if choice_modify == 1:
            add_question = input("\nEnter the question to add or 0 to return: ").strip()

            # return to the modify menu
            if add_question == "0":
                continue

            # check if the inputted question is in the survey question list
            if add_question.lower() in [q.lower() for q in survey_questions]:
                print("\nQuestion already exists.")
                continue

            # adds the new question to the txt file
            if add_question:
                print(f"\nAdded question {add_question} to the survey")
                survey_questions.append(add_question)
                create_survey(survey_questions)

            # This executes if the user input is empty
            else:
                print("Question can't be empty!")
                continue

        #removes a specific question
        elif choice_modify == 2:
            remove_question = check_input("\nEnter the number of question to remove or 0 to return: ",0,len(survey_questions))
            if remove_question == 0:
                continue
            print(f"\nRemoved question {survey_questions[remove_question-1]} from the survey")
            del survey_questions[remove_question-1]
            create_survey(survey_questions)

        # modify specific question
        elif choice_modify == 3:
            select = check_input("\nSelect no. of question to modify or 0 to return: ",0,len(survey_questions))
            if select == 0:
                continue
            new_question = input(f"\nEnter the new question for no. {select}: ").strip()

            # checks if inputted question is in survey question
            if new_question.lower() in [q.lower() for q in survey_questions]:
                print("\nQuestion already exists.")
                continue

            # changes the old question with its specific index
            if new_question:
                print(f"\nChanged {survey_questions[select-1]} to {new_question}")
                survey_questions[select-1] = new_question
                create_survey(survey_questions)

            # this executes if new_question is empty
            else:
                print("New question can't be empty")
                continue

        # exits the modify menu
        elif choice_modify == 0:
            break

def create_survey(survey_questions):
    """
    Takes the survey questions and creates a file named survey_questions.txt
    and then adds the contents of the survey to the file
    """
    #delete all data in the dictionary to ensure consistency
    answers.clear()

    #overwrite survey_questions.txt with the list of survey_question
    with open(filename,"w") as file:
        for line in survey_questions:
            file.write(line + "\n")

def answer_survey(survey):
    """
    Allows the user to answer every question in the survey
    """
    # checks if parameter has elements
    if not survey:
        print("\nThere are currently no questions to answer. Try creating a survey first")
        return None

    num_respondent = check_input("Enter a number of respondents or 0 to return: ",0)
    if num_respondent == 0:
        return None

    #this loop executes according with its num of respondents
    for i in range(num_respondent):
        x = 0
        print("""
        -------------------------------------------------------------------------------
        Choice      1             2              3               4           5
        Response    Strongly      Disagree       Neutral         Agree       Strongly
                    Disagree                                                 Agree    
        -------------------------------------------------------------------------------""")
        # this loop pairs the question with its answer as key and value in the answer dictionary
        while x < len(survey):
            print(f"\nQuestion {x + 1}: {survey[x]}")
            question_answer = check_input(f"Enter Answer for respondent {i + 1} (1,2,3,4,5): ", 1, 5)

            if survey[x] in answers:
                answers[survey[x]].append(question_answer)
            else:
                answers[survey[x]] = [question_answer]
            x += 1

def display_responses(key_answer = None):
    """
    Checks if the survey has been answered and if so, prints it
    """
    # checks if answer dictionary has elements
    if not answers:
        print("\nThere are currently no answers for the survey questions.")
        return

    n = 0
    print("\n=================== SURVEY RESPONSES ===================")
    # this loop unpack the answer dictionary to display the question and its responses
    for key, values in answers.items():
        print(f"\nQuestion {n + 1}: {key}")
        print("Responses: " + " | ".join(str(value) for value in values))

        # checks if display_responses has argument and print the mean of each question
        if key_answer is not None:
            interpretation(key_answer[key])
        n += 1
    print("\n========================================================")

def analyze_results ():
    """
    Analyzes the results of the survey and returns the interpretation based on the Likert Scale
    """
    # check if answer dictionary has elements
    if not answers:
        print("\nThere are currently no results to analyze.")
        return None

    ques_mean = {}      #contains the question with its mean
    list_val = []       #contains all the answer for all respondent

    #this loop appends all values to the list_val
    for values in answers.values():
        for k in values:
            list_val.append(k)

    #this loop calculate mean for each question and store it to a dictionary
    for key, values in answers.items():
        _mean = round(sum(values) / len(values), 2)
        ques_mean[key] = _mean

    # overall mean
    _mean = round(sum(list_val) / len(list_val), 2)
    print("""
    --------------------------------------------------------------------------------
    Mean Range  1.00 - 1.80   1.81 - 2.60    2.61 - 3.40     3.41 - 4.20   4.21 - 5.00
    Response    Strongly      Disagree       Neutral         Agree       Strongly
                Disagree                                                 Agree    
    --------------------------------------------------------------------------------""")
    display_responses(ques_mean)        #responses of each question with its mean
    print('Overall', end =' ')          #overall mean
    interpretation(_mean)

def interpretation(_mean):
    """
    Used to print and interpret the mean for analyze_results function
    """
    if 1.00<=_mean<=1.80:
        print (f"Mean: {_mean} \nInterpretation: Strongly Disagree")
    elif 1.81<=_mean <=2.60:
        print (f"Mean: {_mean} \nInterpretation: Disagree")
    elif 2.61<=_mean <=3.40:
        print (f"Mean: {_mean} \nInterpretation: Neutral")
    elif 3.41<=_mean <=4.20:
        print (f"Mean: {_mean} \nInterpretation: Agree")
    elif 4.21<=_mean <=5.00:
        print (f"Mean: {_mean} \nInterpretation: Strongly Agree")
    print("========================================================")

