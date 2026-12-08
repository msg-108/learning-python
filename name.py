import sys

#sys.argv is a list of arguments given in commandline while running
# sys.arg[0] gives program name i.e name.py , each words as an argument bit "" marks it as one

#sys.exit([arg]), returns argument can be integer or string and terminates the program
#defaulting to 0 (succesful termination)

#check for error
if len(sys.argv) < 2:
    sys.exit("too few argments")
# elif len(sys.argv) > 2:#restricts to one name/argument
#     sys.exit("too many arguments")

#print name
for name in sys.argv[1:]: #slice from 1 to end
    print("Hello, my name is", name)