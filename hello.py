#input user name
name = input("What is your name? \n -->")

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

print(f'hello, "{name}"')
