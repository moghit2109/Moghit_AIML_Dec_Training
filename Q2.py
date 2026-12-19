# Question 2: Student Marks Analysis

marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)

# Display the collections and their data types.
print("Marks list:", marks_list)
print("List data type:", type(marks_list))

print("Marks tuple:", marks_tuple)
print("Tuple data type:", type(marks_tuple))

# Find the highest and lowest marks.
print("Highest mark:", max(marks_list))
print("Lowest mark:", min(marks_list))

# Count students who scored at least 40.
passed_count = marks_list.count(40) + marks_list.count(61) + marks_list.count(78) + marks_list.count(92)
print("Number of students who scored at least 40:", passed_count)

# Check whether every mark is between 0 and 100.
# This expression checks the range of each supplied mark without using a loop.
valid_marks = (
    0 <= marks_list[0] <= 100
    and 0 <= marks_list[1] <= 100
    and 0 <= marks_list[2] <= 100
    and 0 <= marks_list[3] <= 100
    and 0 <= marks_list[4] <= 100
)
print("Are all marks within 0 to 100?", valid_marks)

# A list is mutable, so an element can be changed.
marks_list[0] = 80
print("List after changing the first mark:", marks_list)

# A tuple is immutable, so assigning a new value to one of its elements
# causes a TypeError. Keep the statement commented so this file runs.
# marks_tuple[0] = 80

# Observation: Lists can be modified, but tuple elements cannot be changed.
