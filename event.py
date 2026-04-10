$cat event.py
T = int(input())

def is_valid_ip(ip):
    try:
        part = ip.split(".")
        if len(part) != 4:
            return "INVALID"
         for p in part:
            if p == "":
                return "INVALID"
            num = int(p)
            if num < 0 or num > 255:
                return "INVALID"
        return "VALID"
    except:
        return "INVALID"
for i in range(T):
    ip = input()
    print(is_valid_ip(ip))
