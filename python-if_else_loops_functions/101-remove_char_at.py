#!/usr/bin/python3
def remove_char_at(string, n):
    if len(string) <= n or n < 0:
        return string
    tmp = string
    return tmp[:n] + tmp[n+1:]
