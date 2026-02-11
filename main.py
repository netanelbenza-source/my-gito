def get_line():
    with open("network_traffic.log","r")as t:
        line=t.readlines()
        listi=[]
        for item in line:
            listi.append(item.split(","))
        return listi
s=get_line()
print(s)

