a=input("Enter the value:")
match a:
    case "home":
        print("navigated to home page")
    case "reel":
        print("navigated to reel page")
    case "message":
        print("navigated to message page")
    case "profile":
        print("navigated to profile page")
    case _:
        print("Invalid")
