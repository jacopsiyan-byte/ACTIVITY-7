

score = []
score.append(int(input("enter first quiz score: ")))
score.append(int(input("enter 2nd quiz score: ")))
score.append(int(input("enter 3rd quiz score: ")))
score.append(int(input("enter 4th quiz score: ")))
score.append(int(input("enter 5th quiz score: ")))

average = sum(score) / len(score)
print(f"all scores: {score}")
print(f"total quizzes: {len(score)}")
print(f"average: {average:.2f}")
print("best: ", max(score))
print("lowest: ", min(score))
print("ascending:", sorted(score))
print("descending:", sorted(score, reverse=True)
print("original scores:", score)
