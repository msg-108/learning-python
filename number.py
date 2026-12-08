def main():
    x = get_int("Whats x ?\n-->")
    print(f"x is {x}")

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
            # num = int(input(prompt))
        
        except ValueError:
            #pass
            print("Not an integer")
        
        # else:
            #runs when try doesnt encounter error
        #     return num

        # finally: 
        #     #runs every time

main()