def maxElement(sp):
    r=len(sp)
    if r==0:
        raise ValueError("List is empty")
    mx = sp[0]
    for i in range(1, r):
        if sp[i]>mx:
            mx=sp[i]
    return mx

a = [1, 2, 3]
b = ['a', 'b', 'c']
c = [1.1, 2.2, 3.3]

print(maxElement(a))
print(maxElement(b))
print(maxElement(c))