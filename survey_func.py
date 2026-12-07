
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
    if not survey_questions:
        print("\nThere are currently no survey questions. Try creating a new survey")
    else:
        print("\nCurrent Survey Questions: ")
        for x in range(len(survey_questions)):
            print(f"{x+1}. {survey_questions[x]}")

        while True:
            try:
                select = int(input("\nSelect no. of question to modify or enter 0 to exit: "))

                if select == 0:
                    break

                if select > len(survey_questions) or select < 1:
                    print("Please enter a valid number of the question to modify.")
                    continue

                while True:
                    new_question = input(f"\nEnter the new question for no. {select}: ")
                    if new_question:
                        survey_questions[select-1] = new_question
                        create_survey(survey_questions)
                        break
                    print("New question can't be empty'")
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
        x = 0
        while x < len(survey):
            print(f"\n{x+1}. {survey[x]}")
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
                question_answer = int(input("Enter Answer (1,2,3,4,5): "))
                if (question_answer > 5 or question_answer <1):
                    print("Please enter an integer between 1 and 5")
                    continue
                answers[survey[x]] = question_answer
                x += 1
            except ValueError:
                print("Please enter an integer between 1 and 5")
                continue
        return answers

    return None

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
            print(f"Answer: {answer}")
            n +=1

def analyze_results (answers):
    """
    Analyzes the results of the survey and returns the interpretation based on the Likert Scaleu
    """
    list_val = []
    n = 0
    for values in answers.values():
        list_val.append(values)
        n +=1
    try:
        _mean = sum(list_val)/n
        print("""
                        --------------------------------------------------------------------------------
                        Mean Range  1.00 - 1.80   1.81 - 2.60    2.61 - 3.40     3.41-4.20   4.21 - 5.00
                        response    Strongly      Disagree       Neutral         Agree       Strongly
                                    DisAgree                                                 Agree    
                        --------------------------------------------------------------------------------
                        """)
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

class Survey:
    def __init__(self,name,questions):
        self.name = name
        self.questions = questions

    def get_name(self):
        return self.name

    def add_question(self,question):
        self.questions.append(question)

    def remove_question(self,question):
        self.questions.remove(question)

    def modify_question(self,question_index,new_question):
        self.questions[question_index] = new_question

    def get_questions(self):
        return self.questions

    def get_answers(self):
        answers = []
        for question in self.questions:
            if question.get_answer():
                answers.append(question.get_answer())
        return answers

class Question:
    def __init__(self,name,answer):
        self.name = name
        self.answer = answer

    def get_name(self):
        return self.name

    def get_answer(self):
        return self.answer