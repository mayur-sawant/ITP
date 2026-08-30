def calculator(x, y):
    return x + y    

def even1(x):
    if x % 2 == 0:
        return True
    else:
        return False

def cal(x,y):
    ch = 1
    while (ch != 4):
        ch = int(input("Enter your choice: "))
        print("1. Addition")
        if ch ==4:
            break