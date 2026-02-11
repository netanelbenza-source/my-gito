from  main import get_line
def get_ip(function):
    a=function()

    w=list(map(lambda listi:listi[1],filter(lambda listi:not listi[1].startswith("10")and not listi[1].startswith("192.168"),a)))

    return w
def get_port_senstve(function):
    a = function()
    s=list(filter(lambda listi:listi[3]=="22" or listi[3]== "23" or listi[3]== "3389",a))
    return s



def bytes(function):
    a = function()
    s = list(filter(lambda listi: int(listi[5])>5000, a))
    return s


def labeling(function):
     s=function()

     dicti={str(item):"normal" if int(item[-1])<=5000 else "large" for item in s}
     return dicti
a=labeling(get_line)
print(a)

