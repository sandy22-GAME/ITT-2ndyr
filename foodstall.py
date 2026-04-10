$cat foodstall.py
T = int (input())
for_in range (T)
   N =int (input())
   print 'YEAH' if N % 4 == 2 else 'NOPE';
[24bcsl09@mepcolinux ITT]$cat identity.py
initial sets
L = {"192.168.1.1", "10.0.0.5", "172.16.0.10"}
F = {"10.0.0.5", "192.168.1.50", "8.8.8.8"}
B = {"8.8.8.8", "123.45.67.89"}
both_but_not_blacklisted = (L & F) - B
failed_never_succeeded = F - L)
purely_blacklisted = B - (L | F)
print(f"Successful & Failed (Safe): {both_but_not_blacklisted}")
print(f"Failed only: {failed_never_succeeded}")
print(f"Inactive Blacklist: {purely_blacklisted}")