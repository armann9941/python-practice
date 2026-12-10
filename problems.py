from storage import save_problems
def search_problem():
    search = input("Enter problem name to search: ")
    Found = False
    for problem in problems:
        if problem["name"].lower() == search.lower():
            print("\nProblem found!")
            print("Name: ", problem["name"])
            print("Plateform:", problem["plateform"])
            print("Topic: ", problem["Topic"])
            print("Difficulty: ", problem["diffculty"])
            found = True
        if not found:
            print("Problem not found")
def count_problem():
    difficulty = input("Enter difficulty (Easy / Medium / Hard): ")
    count = 0
    for problem in problems:
        if problem["difficulty"].lower() == difficulty.lower():
            count += 1
    print(f"Total {difficulty} problems: {count}")
    


problems = load_problems()

def add_problems():
    name = input("Enter problem name: ").strip()
    if name == "":
        print("Problem name cannot be empty: ")
        return
    platform = input("Enter platform: ")
    topic = input("Enter topic name: ")
    difficulty = input("Enter difficulty level: "),strip().capitalize() 
    if difficulty not in ["Easy", "Medium", "Hard"]:
        print(("Invalid difficulty"))
        return
    for p in problems:
        if p["name"].lower() == name.lower():
            print("Problem already exits!")
    problem = {
        "name": name,
        "platform": platform,
        "topic": topic,
        "difficulty": difficulty
    }

    problems.append(problem)
    save_problem()
    print("Problem added successfully!")


def view_problems():
    if len(problems) == 0:
        print("No problems found")
    else:
        for i, problem in enumerate(problems, start=1):
            print(
                f"{i}. {problem['name']} | "
                f"{problem['platform']} | "
                f"{problem['topic']} | "
                f"{problem['difficulty']}"
            )


def delete_problems():
    if len(problems) == 0:
        print("No problems available to delete")
    else:
        view_problems()

        try:
            num = int(input("Enter problem number to delete: "))

            if 1 <= num <= len(problems):
                deleted = problems.pop(num - 1)
                save_problem()
                print(deleted["name"], "deleted successfully!")
            else:
                print("Invalid problem number")

        except ValueError:
            print("Please enter a valid number")
