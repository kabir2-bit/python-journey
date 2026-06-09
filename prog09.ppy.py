name = input("Name: ")
college = input("College: ")
roll = input("Roll No: ")

sub1 = float(input("Sub1: "))
sub2 = float(input("Sub2: "))
sub3 = float(input("Sub3: "))
sub4 = float(input("Sub4: "))
sub5 = float(input("Sub5: "))

total = sub1 + sub2 + sub3 + sub4 + sub5
per = total / 5

result = "Fail" if per < 35 else "Pass Class" if per < 50 else "Second Class" if per < 60 else "First Class" if per < 75 else "Distinction"

print("\nTotal =", total)
print("Percentage =", per)
print("Result =", result)