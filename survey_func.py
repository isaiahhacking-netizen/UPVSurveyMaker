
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
            survey_questions = []
            for line in questions:
                survey_questions.append(Question(line))
            return survey_questions

    except FileNotFoundError:
        return []

class Survey:
    respondents = []
    def __init__(self,name,questions):
        self.name = name
        self.questions = questions

    def save_survey(self):
        with open(filename, "w") as file:
            for quest in self.questions:
                file.write(quest.name + "\n")

    def answer_questions(self):
        answers = []
        x = 0
        while x < len(self.questions):
            print(f"\n{x + 1}. {self.questions[x].name}")
            try:
                """
                This table is interchangeable using existing tabulate nodules
                """
                print("""
                    -------------------------------------------------------------------------------
                    choice      1             2              3               4           5
                    response    Strongly      Disagree       Neutral         Agree       Strongly
                                DisAgree                                                 Agree    
                    -------------------------------------------------------------------------------
                    """)
                question_answer = int(input("Enter Answer (1,2,3,4,5): "))
                if question_answer > 5 or question_answer < 1:
                    print("Please enter an integer between 1 and 5")
                    continue

                self.questions[x].answer = question_answer
                answers.append(self.questions[x])
                x += 1
            except ValueError:
                print("Please enter an integer between 1 and 5")
                continue
        self.respondents.extend(answers)

    def modify_question(self):
        print("\nCurrent Survey Questions: ")

        for x in range(len(self.questions)):
            print(f"{x + 1}. {self.questions[x].name}")

        while True:
            try:
                select = int(input("\nSelect no. of question to modify or enter 0 to exit: "))

                if select == 0:
                    break

                if select > len(self.questions) or select < 1:
                    print("Please enter a valid number of the question to modify.")
                    continue

                while True:
                    new_question = input(f"\nEnter the new question for no. {select}: ")
                    if new_question:
                        print(f"Question No. {select-1} changed to {new_question}")
                        self.questions[select - 1].name = new_question
                        self.save_survey()
                        break
                    print("New question can't be empty'")
            except ValueError:
                print("Please enter an integer")
                continue

    def display_answers(self):
        if not self.respondents:
            print("\nThere are currently no answers for the survey questions.")
        else:
            print("\n" + "=" * 5 + "Survey Answers" + "=" * 5)
            n = 1
            for response in self.respondents:
                print(f"\n{n}. {response.name}")
                print(f"Answer: {response.answer}")
                n += 1

    def get_results(self):
        if not self.respondents:
            return "There are currently no answers for the survey questions."
        answers = []
        for response in self.respondents:
            answers.append(response.answer)
        _mean = sum(answers) / len(answers)
        print("""
                                --------------------------------------------------------------------------------
                                Mean Range  1.00 - 1.80   1.81 - 2.60    2.61 - 3.40     3.41-4.20   4.21 - 5.00
                                response    Strongly      Disagree       Neutral         Agree       Strongly
                                            DisAgree                                                 Agree    
                                --------------------------------------------------------------------------------
                                """)
        if 1 <= _mean <= 1.8:
            print(f"\nMean: {_mean} \nInterpretations: Strongly Disagree")
        elif 1.81 <= _mean <= 2.60:
            print(f"\nMean: {_mean} \nInterpretations: Disagree")
        elif 2.61 <= _mean <= 3.40:
            print(f"\nMean: {_mean} \nInterpretations: Neutral")
        elif 3.41 <= _mean <= 4.20:
            print(f"\nMean: {_mean} \nInterpretations: Agree")
        elif 4.21 <= _mean <= 5.00:
            print(f"\nMean: {_mean} \nInterpretations: Strongly Agree")


class Question:
    def __init__(self,name,answer=""):
        self.name = name
        self.answer = answer
