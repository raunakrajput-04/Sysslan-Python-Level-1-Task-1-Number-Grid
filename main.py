# Sysslan IT Solutions Internship
# Level 1 - Task 1: Display a 3x3 Number Grid

grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("3x3 Number Grid:")
print()

for row in grid:
    for number in row:
        print(number, end=" ")
    print()