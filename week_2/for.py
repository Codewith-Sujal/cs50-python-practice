
# This can print a limited times like we can't use this to print million times
# for i in [0,1,2]:
#     print("meow")

# so there is a defined function named range(n):

# for i in range(3): #in this we are not using the i so, we will change it to _ in below code i used
    # print("meow")

# for _ in range(5):
#     print("hellow")

# To be really pythonic 
# print("meow" * 3) #but it's printing together meowmeowmeow and not having space so we use \n
# print("meow\n" * 3) #but there is a space coming at last so we will use here the end="" to remove it.
# print("meow\n" * 3, end="") #we use end="" to remove the last line space from the code
# it's looking like messy so best way is to use the loop.

number = int(input("Enter no. of times meow : "))
if number<0:
    print("invalid number")
for i in range(number):
    print("meow")

    

# while True:
#     n = int(input("what's n : "))
#     if n>0:
#         break
# for _ in range(n):
#     print("meow")
