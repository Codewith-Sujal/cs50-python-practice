name = input("What's your name : ")

# if name == "harry" or name == "sujal" or name == "roe":
#     print("Griffindor")
# elif name == "Draco":
#     print("slytherin")
# else:
#     print("who?")

# match statement

# match name:
    # case "sujal":
    #     print("Griffindor")
    # case "roe":
    #     print("Griffindor")
    # case "draco":
    #     print("Griffindor")
    # case "drake":
    #     print("slytherin")
    # case _:
    #     print("who?")

#in more concise code 

match name:
    case "sujal" | "roe" | "draco" :
        print("Griffindor")
    case "drake":
        print("slytherin")
    case _:
        print("who?")