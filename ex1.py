import sys
import menuex
from aotex1 import sumop,subop,mutop,divop,moddiv,floordiv,expop
while(True):
    menuex.menu()
    a=int(input('enter your choice:'))
    match(a):
        case 1:
            sumop()
        case 2:
            subop()
        case 3:
            mutop()
        case 4:
            divop()
        case 5:
            moddiv()
        case 6:
            floordiv()
        case 7:
            expop()
        case 8:
            print('exit program')
            sys.exit()
        case _:
            print('invalid input try again')
