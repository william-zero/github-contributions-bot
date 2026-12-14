"""
Roman numeral converter with an identity crisis.
Converts to and from Roman numerals, then questions why anyone still needs this.
"""

def to_roman(num):
    val = [1000,900,500,400,100,90,50,40,10,9,5,4,1]
    syms = ['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
    result = ''
    for i in range(len(val)):
        while num >= val[i]:
            result += syms[i]
            num -= val[i]
    return result

def from_roman(s):
    vals = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    s = s.upper()
    total = 0
    for i in range(len(s)):
        if i + 1 < len(s) and vals[s[i]] < vals[s[i+1]]:
            total -= vals[s[i]]
        else:
            total += vals[s[i]]
    return total

# demo
for n in [1, 4, 9, 14, 42, 99, 2024, 3999]:
    r = to_roman(n)
    back = from_roman(r)
    print(f"{n:5} → {r:15} → {back}  {'✓' if back == n else '✗'}")

print("\nFun fact: The Romans had no zero. Try asking MCMXCIX to do your taxes.")
