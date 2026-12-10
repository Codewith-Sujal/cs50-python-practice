# x = int(input("Enter the value of x : "))
# y = int(input("Enter the value of y : "))

'''z = x+y IF WE WRITE LIKE THIS THEN IT WILL SHOW 12 AS ANS FOR X = 1 & Y = 2. 
        BECAUSE IT CONCATINATES AS STRING. SO WE WRITE AS BELOW BY CONVERTING TO INT'''

'''Integer (int) are numbers like 0,1,2,-1,-2 etc,..'''
# z = x+y
# print(z)

# print(x+y)

'''float - is a floating point numbers with decimal point in it. like 0.122 etc,..'''

a = float(input("Enter the value of a : "))
b = float(input("Enter the value of b : "))
c=a+b

'''print(int(c)) if we convert using the int then it will not do round of perfectly like 5.5 to 6. 
        But if we use round() method then it will perfectly do rounding off.'''
# print(round(c))

# print(f"{c:,}") #if we use this it perfectly distributes numbers greater then 1000 with commas to make it redable.

# d = a/b
# print(d)
# print(round(d,2)) here 2 is till how much digits we want to show the number while rounding off.

# print(f"{c:.2f}") another method of rounding of