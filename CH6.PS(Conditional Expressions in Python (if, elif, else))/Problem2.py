## Check Whether a Student Has Passed or Failed
##Conditions:
# Total marks must be at least 40%
# Each subject must have at least 33 marks

sub1 = int(input("Enter marks of subject 1: "))
sub2 = int(input("Enter marks of subject 2: "))
sub3 = int(input("Enter marks of subject 3: "))

total = sub1 + sub2 + sub3
percentage = (total / 300) * 100

if percentage >= 40 and sub1 >= 33 and sub2 >= 33 and sub3 >= 33:
    print("Student is PASS")
else:
    print("Student is FAIL")

print("Total Marks:", total)
print("Percentage:", percentage)

