def main():
    #input numbers
    x = float(input("What is x? \n -->"))
    y = float(input("What is y? \n -->"))

    #print sum
    print(f"Sum = {add(x,y):,}")
    
def add(x,y):
    return round(x+y,2) #round to 2 decimal

main()