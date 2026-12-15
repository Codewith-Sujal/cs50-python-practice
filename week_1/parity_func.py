def main():
    a = int(input("What's a : "))
    if is_even(a):
        print("Given number is Even")
    else:
        print("Given number is Odd")

def is_even(n):
    if n%2==0:
        return True
    else:
        return False
main()