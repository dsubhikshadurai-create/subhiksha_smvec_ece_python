a=str(input("enter choice:"))
b=int(input("Enter quantity:"))
match a:
    case "pizza":
        print("total:",250*b)
    case "burger":
        print("total:",120*b)
    case "sandwich":
        print("total:",100*b)
    case "pasta":
        print("total:",180*b)
    case _:
        print("Invalid")

