
# <--------------Greatest of three numbers--------------------->

# a = int(input("Enter a number: "))
# b = int(input("Enter a number: "))
# c = int(input("Enter a number: "))

# if a > b and a > c:
#     print(f"{a} is the largest number.")
# elif b > a and b > c:
#     print(f"{b} is the largest number.")            
# else:
#     print(f"{c} is the largest number.")

# print(f"The largest number is: {max(a, b, c)}")



# unit = int(input("Enter a number: "))

# if unit <=100:
#     bill = 0*unit
#     print("You have free electricity.")

# elif unit >100 and unit <=200:
#     bill = (unit - 100) * 5
#     print(f"You have to pay {bill} per unit.")

# elif unit >200 and unit <=300:
#     bill = (unit - 200) * 7 + (100 * 5)
#     print(f"You have to pay {bill} per unit.")  

# else:
#     bill = (unit - 300) * 10 + (100 * 7) + (100 * 5)
#     print(f"You have to pay {bill} per unit.") 
    


# pack = float(input("Enter the package: "))

# if pack <=4:
#     print("No tax applicable.")
#     tax = 0
# elif pack > 4 and pack <= 8:
#     tax = 0.05 * pack
#     print(f"Tax applicable is: {tax}")
# elif pack > 8 and pack <= 12:
#     tax = 0.10 * pack
#     print(f"Tax applicable is: {tax}")
# else:
#     tax = 0.15 * pack
#     print(f"Tax applicable is: {tax}")  


# n = int(input("Enter a number: "))

# if n < 1000:
#     print("0% Discount.")
# elif n < 1000 and n < 1500:
#     price = n * 0.10
#     print(f"10% Discount. You have to pay: {price}")
# elif n < 1500 and n < 2000:
#     price = n * 0.15
#     print(f"15% Discount. You have to pay: {price}")
# else:
#     price = n * 0.20
#     print(f"20% Discount. You have to pay: {price}")

# n = int(input("Enter a number: "))

# if n == 1:
#     print("Monday")
# elif n == 2:
#     print("Tuesday")        
# elif n == 3:
#     print("Wednesday")
# elif n == 4:
#     print("Thursday")
# elif n == 5:
#     print("Friday") 
# elif n == 6:
#     print("Saturday")
# elif n == 7:
#     print("Sunday")

# else:
#     print("Invalid input. Please enter a number between 1 and 7.")


# n1 = int(input("Enter a number: "))
# n2 = int(input("Enter a number: "))

# if "+" in input("Enter an operation (+, -, *, /): "):
#     sum = n1 + n2
#     print(f"The sum of {n1} and {n2} is: {sum}")
    
# elif "-" in input("Enter an operation (+, -, *, /): "):
#     sub = n1 - n2
#     print(f"The difference of {n1} and {n2} is: {sub}")

# elif "*" in input("Enter an operation (+, -, *, /): "):
#     mul = n1 * n2
#     print(f"The product of {n1} and {n2} is: {mul}")

# elif "/" in input("Enter an operation (+, -, *, /): "):
#     div = n1 / n2
#     print(f"The division of {n1} and {n2} is: {div}")

# else:
#     print("Invalid operation. Please enter a valid operation (+, -, *, /).")

# <------------------------------------------------MATCH CASE STATEMENT----------------------------------------------------->

# n1=int(input("Enter your choice: "))
# n2=int(input("Enter your choice: "))

# choice = input("Enter an operation (+, -, *, /): ")

# match(choice):
#     case "+":
#         sum = n1 + n2
#         print(f"The sum of {n1} and {n2} is: {sum}")
#     case "-":
#         sub = n1 - n2
#         print(f"The difference of {n1} and {n2} is: {sub}")
#     case "*":
#         mul = n1 * n2
#         print(f"The product of {n1} and {n2} is: {mul}")
#     case "/":
#         div = n1 / n2
#         print(f"The division of {n1} and {n2} is: {div}")
#     case _:
#         print("Invalid operation. Please enter a valid operation (+, -, *, /).")


# n = int(input("Enter a number: "))
# for i in range (2, n*2, 2):
#     print(i)


# n = int(input("Enter a number: "))
# for i in range(1, n+1, 2):
#     print(i)

# n = int(input("Enter a number: "))
# for i in range(n, n*10+1, 5):
#     print(i)

# n = int(input("Enter a number: "))
# for i in range(n, 0, -1):
#     print(i)

# strt = int(input("Enter a starting number: "))
# end = int(input("Enter an ending number: "))

# if strt > end:
#     for i in range(strt,end-1, -1):
#         print(i)
# else:
#     for i in range(strt, end+1):
#         print(i)


# n = int(input("Enter a number: "))

# for i in range(1,n+1):
#     if n % 2 == 0:
#         even = n*2
#         print(f" {n} is a even number and square of {n} is {even}.")

#     if n % 2 != 0:
#         odd = n*3
#         print(f" {n} is a odd number and cube of {n} is {odd}.")

# n = int(input("Enter a number: "))

# for i in range (1, n+1):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()

# n = int(input("Enter a number: "))

# for i in range (n, 0, -1):
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()

# n = int(input("Enter a number: "))

# for i in range (n, 0, -1):
#     for j in range (n, i-1, -1):
#         print(j, end=" ")
#     print()


# n = int(input("Enter a number: "))

# for i in range (1, n+1):
#     for j in range (n, i-1, -1):
#         print(j , end=" ")
#     print()

# n = int(input("Enter a number: "))

# ad=1
# for i in range (1,n):
#     for j in range (1, i+1):
#         print(n, end=" ")
#         ad=ad+1                                                               
#     print()


# n = int(input("Enter a number: "))

# for i in range (1,6):
#     for j in range (1, i+1):
#         print(i%2, end=" ")   
#     print()    


# n = int(input("Enter a number: "))

# n = 5
# for i in range (1,6):
#     print(" " * (n-i) + "*"*i)


# n = 5
# for i in range (1,6):
#     print(" " * (n-i) + "*"*i)
# for i in range (4,0,-1):
#     print(" " * (n-i) + "*"*i)


# n = 5

# for i in range (97, 105):
#     for j in range (i-1,100):
#         print(chr(j), end=" ")
#     print()

# n = 1234
# count = 0

# while n > 0:
#     count=count+1
#     n=n//10
#     print(count)

# num=1234
# sum=0

# while num ! = 0
#     rem=num%10
#     sum=sum+rem
#     num=num//10
#    print(sum) 


# n=121
# rev=0

# while n > 0:
    
#     rem=n%10
#     rev = rev*10+rem
#     n=n//10
# print(rev),

# arr = [10,20,30,40,50,60,70]

# print(arr[:3])
# print(arr[::2])
# print(arr[1::2])
# print(arr[-3:-1])


# arr = [2,3,4,[1,2,3],[2,3,4]]

# print(arr[3][1])

# arr=[86,78,90,34,3]

# arr.sort()
# print(arr[0])
    
# arr=[10,78,90,34,3,10]

# for i in range(len(arr)):
#     if arr[0]==10:
#         arr[0]=100
# print(arr)

# arr = [10,20,30,40,50]

# arr.reverse()
# print(arr)

# arr[::-1]

# for i in range(len(arr)-1,-1,-1):
#     print(arr[i],end=" ")

# strt = 0
# end = len(arr)-1

# while (strt < end):
#     arr[strt],arr[end] = arr[end],arr[strt]
#     strt+=1
#     end-=1
# print(arr)