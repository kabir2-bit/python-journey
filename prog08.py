name = input("Enter Name: ")
college = input("Enter College Name: ")
roll_no = input("Enter Roll Number: ")

sub1 = float(input("Enter Subject 1 Marks: "))
sub2 = float(input("Enter Subject 2 Marks: "))
sub3 = float(input("Enter Subject 3 Marks: "))
sub4 = float(input("Enter Subject 4 Marks: "))
sub5 = float(input("Enter Subject 5 Marks: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
average = total / 5
percentage = (total / 500) * 100

print("\nName:", name)
print("College Name:", college)
print("Roll No:", roll_no)

print("Subject 1:", sub1)
print("Subject 2:", sub2)
print("Subject 3:", sub3)
print("Subject 4:", sub4)
print("Subject 5:", sub5)

print("\nTotal Marks:", total)
print("Average Marks:", average)
print("Percentage:", percentage)

if percentage >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")