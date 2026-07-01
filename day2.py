#  <------------------------------------------------MATCH CASE STATEMENT----------------------------------------------------->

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