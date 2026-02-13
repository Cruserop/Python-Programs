n = int(input("Enter the number of scores: "))
scores = []

for _ in range(n):
    score = int(input("Enter a score: "))
    scores.append(score)

unique_scores = list(set(scores))  
unique_scores.sort(reverse=True)  

if len(unique_scores) > 1:
    runner_up = unique_scores[1]       
    print(f"The runner-up score is: {runner_up}")
else:
    print("Not enough unique scores to find a runner-up.")