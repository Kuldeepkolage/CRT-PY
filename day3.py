# def factorial (n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
# print(factorial(5)) 


# n = int(input("Enter a number: "))

# def show(n):
#     for i in range(1, n + 1):
#         print(i)

# show(n)        

# recursive function to find sum of first n numbers

# n = int(input("Enter a number: "))

# def sumOfNumbers(n):
#     if n == 0:
#         return 0
#     else:
#         return n + sumOfNumbers(n - 1)
# # print("Sum of first", n, "numbers is:", sumOfNumbers(n)) 

# class Student:
#     name = "Kuldeep Kolage"
#     clgName = "VCET"


# def __init__ (self, fullName="anonymous"):
#     self.firstName = fullName
#     self.clgName = "Let's check"

# class Student:
#     def __init__(self, name, mark1, mark2, mark3):
#         self.name = name
#         self.marks = [mark1, mark2, mark3]

#     def print_average(self):
#         avg = sum(self.marks) / len(self.marks)
#         print(f"{self.name}'s average mark is: {avg:.2f}")


# student1 = Student("Kuldeep", 85, 90, 78)
# student1.print_average()

# class Employee():
#     def __init__(self, role , dept, salary):
#         self.role = role
#         self.dept = dept
#         self.salary = salary

#     def display_info(self):
#         print(f"Employee Role: {self.role}")
#         print(f"Employee Department: {self.dept}")
#         print(f"Salary: ${self.salary:.2f}")

# e1 = Employee("Software Engineer", "IT", 75000)

# class Engineer(Employee):

#     def __init__ (self, name , age, role , dept, salary):
#         self.name = name
#         self.age = age
#         super().__init__(role, dept, salary)

#     def display_info(self):
#         print(f"Engineer Name: {self.name}")
#         print(f"Engineer Age: {self.age}")
#         super().display_info()


