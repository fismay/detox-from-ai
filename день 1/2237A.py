#https://codeforces.com/problemset/problem/2237/A

n = int(input())
for i in range (n):
    k = int(input())
    s = input().split()
    s = [int(x) for x in s]
    for j in range(k-1):
        for p in range(j+1, k):
            if s[j]<s[p]:
                s[p] = s[j]
    print(sum(s))
