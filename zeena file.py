
# Q1 الحل

stdmarks = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    mark = int(input("Enter student mark: "))

    stdmarks.append([name, mark])

# insert new student in position 3
stdmarks.insert(3, ["Ahmed", 70])

# replace the third name
stdmarks[2][0] = "Ali"

# find passed students
passedStudents = []

for student in stdmarks:
    if student[1] >= 50:
        passedStudents.append(student)

# display passed students
print("Passed Students:")
for student in passedStudents:
    print(student[0], student[1])

# -----------------------------------------------------------------
# Q2 الحل
num = int(input("Enter a positive integer: "))
sum = 0

while num > 0:
    digit = num % 10
    sum = sum + digit
    num = num // 10

print("Sum of digits =", sum)

# --------------------------------------------------------------

# Q3 الحل
num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial =", fact)

#---------------------------------------------------------------
#Q4 الحل
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

largest = a

if b > largest:
    largest = b

if c > largest:
    largest = c

print("Largest number is:", largest)



#-------------------------------------------------------------
#Q5 الحل
n = int(input("Enter N: "))
sum = 0

for i in range(1, n + 1):
    sum = sum + i

print("Sum =", sum)




#--------------------------------------------------------------

#Q6 الحل

num = int(input("Enter an integer: "))
count = 0

while num != 0:
    num = num // 10
    count += 1

print("Number of digits =", count)


#-----------------------------------------------------------------

#Q7 الحل

numbers = []
primes = []

n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

for num in numbers:
    if num > 1:
        isPrime = True
        for i in range(2, num):
            if num % i == 0:
                isPrime = False
                break

        if isPrime:
            primes.append(num)

prime_tuple = tuple(primes)

print("Prime numbers in tuple:", prime_tuple)


#---------------------------------------------------------

#Q8 الحل

employees = []

n = int(input("How many employees? "))

for i in range(n):
    name = input("Enter employee name: ")
    employees.append(name)

employees.sort()

print("Sorted names:")
for name in employees:
    print(name)



    # Thank you
