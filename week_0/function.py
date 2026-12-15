def main():
    x = int(input("What's x : "))
    print("x squared is",square(x))

def square(n):
    return n**2 #or return pow(n,2)

main()

def hello(to="world"): 
    print("Hello",to)

hello()
name = input("Enter Your name :")
hello(name)