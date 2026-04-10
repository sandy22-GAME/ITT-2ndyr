
[24bcsl09@mepcolinux ITT]$cat ipv4.py 
T = int(input())

for i in range(T):
    values = input().split()
    X = int(values[0])
    Y = int(values[1])
    if X < Y:
        print("FIRST")
    elif Y < X:
        print("SECOND")
    else:
        print("ANY")
