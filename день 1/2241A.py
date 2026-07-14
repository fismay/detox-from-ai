#https://codeforces.com/problemset/problem/2241/A

n = int(input())
for i in range (n):
    k,m = list(map(int,input().split()))
    if m>k: print('NO')
    elif m==k: print('YES')
    else:
        if k%m==0: print('YES')
        else: print('NO')