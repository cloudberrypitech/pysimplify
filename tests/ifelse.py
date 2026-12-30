def ifelse(if_command, else_command, requirement):
    if requirement:
        if_command()
    else:
        else_command()

def hello():
    print("True")
def no():
    print("False")
req = 1 < 2
ifelse(hello, no, req)
req = 1 > 2
ifelse(hello, no, req)