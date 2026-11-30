scores = []
for i in range(1, 6):
    while True:
        score = int(input(f"Enter score {i}: "))
        if 0 <= score <= 10:
            scores.append(score)
            break
        print("aye your cheating, enter a score 0-10 ONLY!")

print("original score:", scores)
backup_scores = scores.copy()
print("Backup successfully created.")
while True:
    print("--- MENU ---")
    print("1. Display Scores")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Scores")
    print("9. Reverse Scores")
    print("10. Clear Scores")
    print("11. Restore Original Scores")
    print("12. Exit")

    choice = int(input("\nEnter your choice: "))
    if choice == 1:
        print("Current Scores:", scores)
    elif choice == 2:
        added = int(input("Enter score to add: "))
        if 0 <= added <= 10:
            scores.append(added)
            print("Updated Scores:", scores)
            break
        print("Invalid score! Enter a score ONLY from 0 to 10.")

    elif choice == 3:
        while True:
            insert = int(input("Enter score to insert: "))
            if 0 <= insert <= 10:
                break
            print("Invalid score! Enter a score from 0 to 10.")
        index = int(input(f"Enter index (0 to {len(scores)}): "))
        if 0 <= index <= len(scores):
            scores.insert(index, insert)
            print("Updated Scores:", scores)
        else:
            print("Invalid index!")

    elif choice == 4:
        if len(scores) == 0:
            print("List is empty.")
        else:
            removed = int(input("Enter score to remove: "))
            if removed in scores:
                scores.remove(removed)
                print("Updated Scores:", scores)
            else:
                print("Score not found.")

    elif choice == 5:
        if len(scores) == 0:
            print("List is empty.")
        else:
            print("Removed Last Score:", scores.pop())
            print("Updated Scores:", scores)

    elif choice == 6:
        if len(scores) == 0:
            print("List is empty.")
        else:
            search = int(input("Enter score to search: "))
            if search in scores:
                print("Number of Occurrences:", scores.count(search))
                print("First Index:", scores.index(search))
            else:
                print("Score not found.")

    elif choice == 7:
        if len(scores) == 0:
            print("No scores available for statistics.")
        else:
            print("===SCORE OUTCOME===")
            print("Scores:", scores)
            print("Number of Scores:", len(scores))
            print("Total Score:", sum(scores))
            print(f"Average Score: {sum(scores) / len(scores):.2f}")
            print("Highest Score:", max(scores))
            print("Lowest Score:", min(scores))

    elif choice == 8:
        print("[A] Ascending\n[D] Descending")
        order = input("Enter sorting order: ").upper()
        if order == "A":
            scores.sort()
            print("Sorted Scores:", scores)
        elif order == "D":
            scores.sort(reverse=True)
            print("Sorted Scores:", scores)
        else:
            print("Invalid!")
    elif choice == 9:
        scores.reverse()
        print("Reversed Scores:", scores)

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print("Current Scores:", scores)

    elif choice == 11:
        scores = backup_scores.copy()
        print("Original scores successfully restored.")
        print("Current Scores:", scores)

    elif choice == 12:
        print("Thank you for using the system!")
        break

    else:
        print("Invalid menu choice!")