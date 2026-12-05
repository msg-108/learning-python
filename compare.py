def main():

    #input numbers
    x = int(input("Enter value of x: "))
    y = int(input("Enter value of y: "))

    if is_equal(x,y):
        print("x is equal to y")
    else:
        compare(x,y)
def compare(x,y):
    if x>y:
        print("x is greater than y")

    else:
        print("y is greater than x")


def is_equal(x,y):
    return x == y

main()
