t=int(input())
for i in range (t): 
    n=int(input())
    a=list(map(int,(input().split())))
    s=0 
    for v in a: 
        s^=v
    if n%2==1: 
        print (s)
    elif s==0: 
        print (0)
    else: 
        print (-1) 
