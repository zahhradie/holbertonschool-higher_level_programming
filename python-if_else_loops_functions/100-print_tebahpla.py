#!/usr/bin/python3
a = 122
flag = 0
for i in range(26):
    if flag % 2 == 0:
        print("{:s}".format(chr(a)), end='')
        a = a - 33
        flag = flag + 1
    else:
        print("{:s}".format(chr(a)), end='')
        a = a + 31
        flag = flag + 1
