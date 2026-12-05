def main():
    num = get_num()
    meow(num)

#get a number from user
def get_num():
    while True:
        num = int(input("Enter a number: "))

        #validate for positive integer
        if num > 0 :
            return num

#print meow
def meow(n):
    for _ in range(n):
        print("meow")
        #print("meow\n" * 3, end="")

main()