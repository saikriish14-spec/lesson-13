num1 = int(input("Enter the first  number :"))
num2 = int(input("Enter the second number :"))       



for i in range(num1,num2+1):  # 10 11 
     
    for j in range(2,i):           # range(2,10) 2 3 4 5 6 7 8 9 
        
        if i%j==0:
            break
    else:
        print(f"{i} is a prime number")

