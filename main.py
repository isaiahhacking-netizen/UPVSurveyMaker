import survey_func as sf

def main():
    """
        Displays a command line interface and allows the user to choose different options / actions in a continuous loop
    """
    while True:
        print("\n"+"-"*5 + "Custom Survey Creator and Response Analyzer" + "-"*5)
        print("1. Create New Survey\t 4. Display Survey Responses")
        print("2. Modify Question\t\t 5. Analyze Survey Results")
        print("3. Answer Survey\t\t 6. Exit Program")

        user_input = sf.check_input("\nEnter option 1-6: ",1,6)

        #Create a new survey and write into survey_questions.txt
        if user_input == 1:
            print("\n" + "="*10 + "Create New Survey" + "="*10)
            questions = []
            n = sf.check_input("Enter number of questions or 0 to exit: ",0)

            if n == 0:
                continue

            i = 0
            #loop to repeatedly append question to the list
            while i < n:
                survey_q = input(f"Enter question {i + 1}: ").strip()

                if not survey_q:
                    print("Question can't be empty!")
                    continue
                if survey_q.lower() in [q.lower() for q in questions]:
                    print("Question already exists!")
                    continue

                questions.append(survey_q)
                i += 1

            sf.create_survey(questions)
            print("\nSurvey successfully created!")

        #call modify question function with from survey_questions.txt questions
        elif user_input ==2:
            sf.modify_questions(sf.load_questions())

        #call answer survey function with from survey_questions.txt questions
        elif user_input ==3:
            sf.answer_survey(sf.load_questions())

        #call display responses function
        elif user_input ==4:
            sf.display_responses()

        #call analyze result function
        elif user_input ==5:
            sf.analyze_results()

        #exits the program
        elif user_input ==6:
            print ("\nProgram ended. Thank you!")
            break

main()


