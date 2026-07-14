#https://codeforces.com/problemset/problem/2234/A

n = int(input())
for i in range (n):
    k = int(input())
    s = input().split()
    s = [int(x) for x in s]
    s.sort(reverse=True)
    if k==2: print(*s)
    else:
        c = 'YES'
        for j in range(k-2):
            if s[j]%s[j+1]!=s[j+2]:
                c = 'NO'
                break
        if c=='YES': print(*s[:2])
        else: print(-1)