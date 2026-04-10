 permu.py
import itertools
string = '123'
string = itertools.perumutation(string)
result = [''.join(s)for s in (string)]
print(string)