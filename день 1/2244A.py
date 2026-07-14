#https://codeforces.com/contest/2244/problem/A

n = int(input())
for i in range (n):
    k = int(input())
    s = input()
    symb = s.count('#')
    it = 0
    p = 0
    s = s.split('*')
    s.sort()
    print((len(s[-1])+1)//2)
    #print(s)
        

