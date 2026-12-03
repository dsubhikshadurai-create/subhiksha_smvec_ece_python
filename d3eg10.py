a=input("Enter the value:")
match a:
    case "Critical":
        print("accident")
    case "high pricising":
        print("call doctor")
    case "normal":
        print("no problem")
    case "general":
        print("tablet")
    case _:
        print("invalid")
