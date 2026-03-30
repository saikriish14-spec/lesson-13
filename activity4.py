num1 = int(input("Enter a number that is 4 digits or more: "))
counter = 0
counter = counter + 1   
product=0
while num1>0 :

    digit=num1%10    # 102%10 -----> 2          10%10 ---->  0    1%10 -----> 1
    print(digit)
    product=product*digit   
    num1=num1//10    # 102//10 -----> 10         10// 10 -----> 1    1//10 -----> 0     