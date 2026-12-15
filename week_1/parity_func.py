def main():
    a = int(input("What's a : "))
    if is_even(a):
        print("Even")
    else:
        print("Odd")

def is_even(n):
    if n%2==0:
        return True
    else:
        return False
main()