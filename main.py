import survey_func as sf

def main():
    answers = {}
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

                n = 0
                while True:
                    survey_q = input(f"\nEnter question no. {n+1} or enter 0 to finish: ")
                    if not survey_q:
                        print("Question can't be empty!")
                        continue
                    if survey_q == "0" and n == 0:
                        print("Survey can't be empty!'")
                        continue
                    if survey_q == "0":
                        sf.create_survey(questions)
                        break
                    questions.append(survey_q)
                    n += 1
            if user_input ==2:
                sf.modify_questions(sf.load_questions())
            if user_input ==3:
                answers = sf.answer_survey(sf.load_questions())
            if user_input ==4:
                sf.display_responses(answers)
            if user_input ==5:
                print (sf.analyze_results(answers))
            if user_input ==6:
                break
        except ValueError:
            print("Invalid Option, Please try again")
            continue

main()


