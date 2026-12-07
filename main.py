import survey_func as sf

def main():
    current_survey = sf.Survey("Test",sf.load_questions())
    """
    Displays a command line interface and allows the user to choose different options / actions in a continuous loop
    """
    while True:
        print("\n"+"-"*5 + "Custom Survey Creator and Response Analyzer" + "-"*5)
        print("1. Create New Survey\t 4. Display Survey Responses")
        print("2. Modify Question\t 5. Analyze Survey Results")
        print("3. Answer Survey\t 6. Exit Program")
        try:
            user_input = int(input("Enter option 1-6: "))
            if user_input > 6 or user_input < 1:
                print("Invalid Option, Please try again")
                continue

            if user_input == 1:
                #Create a new survey and write into survey_questions.txt
                print("\n" + "="*10 + "Create New Survey" + "="*10)
                questions = []

                n = int(input("Enter the number of questions: "))

                for i in range(n):
                    survey_q = input(f"\nEnter question no. {i+1} ")
                    if not survey_q:
                        print("Question can't be empty!")
                        continue
                    questions.append(sf.Question(survey_q))

                current_survey = sf.Survey("Test", questions)
            if user_input ==2:
                current_survey.modify_question()
            if user_input ==3:
                current_survey.answer_questions()
            if user_input ==4:
                current_survey.display_answers()
            if user_input ==5:
                current_survey.get_results()
            if user_input ==6:
                break
        except ValueError:
            print("Invalid Option, Please try again")
            continue

main()
