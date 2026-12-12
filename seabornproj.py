import matplotlib.pyplot as plt
import seaborn as sns

students = ["Kylian","Jeremy","Thiago","Bernado","Lionel","Tom","Jack"]
scores = [83,29,38,99,27,54,37]
print("GUESS THE HIGHEST")
print("Students",students)
guess = input("Who do you think scored the highest").strip().capitalize
highest = students[scores.index(max(scores))]
if guess == highest:
    print("You guessed right")
else:
    print("Nice try,The highest was",highest)

sns.barplot(x=students,y=scores,hue=students,legend=False)
plt.title("Student Scores")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.show()