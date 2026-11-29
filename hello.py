#input user name
#remove whitespace and capitalize users  name
name = input("What is your name? \n -->").strip().title()

#split user name 

first, last = name.split(" ")

#greet user
#print(*objects, sep=' ', end='\n', file=None, flush=False)

print ("hello, " + name)

print("hello,", name)

print("hello", name, sep=", " )

print('hello, ', end='')
print(name)

print(f'hello, {name}')

#quotation in print

print(f"hello, \"{name}\"")

print(f'hello, "{first}"')
