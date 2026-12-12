"""
input: A128BC62DF56
OUTPUT:F821DC62BA65

"""
n = input()
chars = []
s = ""
r = ""


for ch in n:
  if ch.isalpha():
    chars.append(ch)


for ch in n:
  if ch.isalpha():
    
    if r != "":
      s += r
      r = ""
    s += chars.pop()
  elif ch.isdigit():
    
    r = ch + r


s += r

print(s)
