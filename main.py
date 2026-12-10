from storage import load_problems
from problems import (
    add_problems,
    view_problems,
    delete_problems,
    search_problem,
    count_problems
)

problems = load_problems()

while True:
    print("\n===== Coding Practice Tracker =====")
    print("1. Add problem")
    print("2. View problems")
    print("3. Delete problem")
    print("4. Search problem")
    print("5. Count problems")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_problems(problems)

    elif choice == "2":
        view_problems(problems)

    elif choice == "3":
        delete_problems(problems)

    elif choice == "4":
        search_problem(problems)

    elif choice == "5":
        count_problems(problems)

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")