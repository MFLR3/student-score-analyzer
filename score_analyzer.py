import numpy as np
import matplotlib.pyplot as plt


# -------------------------------
# Generate random student scores
# -------------------------------

scores = np.random.randint(50, 100, 100)  # 100 students with scores between 50–100


# -------------------------------
# Basic statistics
# -------------------------------

average = np.mean(scores)
highest = np.max(scores)
lowest = np.min(scores)

above_average = scores[scores > average]  # filter scores above the average

print("Scores:", scores)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Scores above average:", above_average)


# -------------------------------
# Curve the exam (add 5 points)
# -------------------------------

curved_scores = scores + 5  # vectorized operation: adds 5 to every score
print("Curved scores:", curved_scores)


# -------------------------------
# Find top students
# -------------------------------

top_students = scores[scores > 90]  # students scoring above 90
print("Top students:", top_students)


# -------------------------------
# Count students who passed
# -------------------------------

passed_students = scores[scores > 70]  # pass mark is > 70
print("Students passed (pass mark > 70):", passed_students)


# -------------------------------
# Matrix example (multiple exams)
# -------------------------------

# Create a matrix of scores:
# rows = students, columns = homework / midterm / final
scores_matrix = np.random.randint(50, 100, (100, 3))

print("Score matrix:\n", scores_matrix)

# weights for each exam component
weights_vector = np.array([0.3, 0.3, 0.4])

# matrix multiplication calculates weighted final grades
final_grades = scores_matrix @ weights_vector

print("Final grades:", final_grades)

top_score = np.max(final_grades)
print("Top score:", top_score)


# -------------------------------
# Matplotlib example
# -------------------------------

# generate 500 simulated exam scores using a normal distribution
matplotlib_scores = np.random.normal(70, 10, 500)

print("Average score:", np.mean(matplotlib_scores))
print("Highest score:", np.max(matplotlib_scores))
print("Lowest score:", np.min(matplotlib_scores))

# plot histogram of score distribution
plt.hist(matplotlib_scores, bins=20)

plt.title("Exam Score Distribution")
plt.xlabel("Score")
plt.ylabel("Number of Students")

# display the graph
plt.show()
