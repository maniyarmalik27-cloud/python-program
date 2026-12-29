# Dictionary of 5 students and their marks
marks = {
    "Ali": 85,
    "Rahul": 92,
    "Priya": 78,
    "Sana": 90,
    "Arjun": 66
}

# Calculate average, highest and lowest
average = sum(marks.values()) / len(marks)
highest = max(marks.values())
lowest = min(marks.values())

# Find names of highest and lowest scorers
highest_student = max(marks, key=marks.get)
lowest_student = min(marks, key=marks.get)

print("Marks:", marks)
print("Average Marks:", average)
print("Highest Marks:", highest, "by", highest_student)
print("Lowest Marks:", lowest, "by", lowest_student)