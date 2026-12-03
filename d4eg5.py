a=int(input("Enter performance rate:"))
match a:
    case 5:
        print("Excellent")
    case 4:
        print("Very good")
    case 3:
        print("Good")
    case 2:
        print("Average")
    case 1:
        print("poor")
    case _:
        print("Invalid")
