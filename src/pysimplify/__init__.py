"""
Simplify your python by using pysimplify. 
Pysimplify allows you to use complex python commands in a simple function or class environment, allowing you to reduce the lines of code in any of your code.
"""
def ifelse(if_command, else_command, requirement):
    if requirement:
        if_command()
    else:
        else_command()

def hello():
    print("hello")
def no():
    print("no")
req = 1 < 2
ifelse(hello, no, req)