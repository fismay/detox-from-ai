def solve_1(s_one,s_two,k):
    s = 0
    for i in range(len(s_one)):
        if s_two[i]>s_one[i]:
            return -1
        s+=(s_one[i] - s_two[i])
    return s

def solve_2(s_one,s_two,k):
    s = 0
    s_one = sorted(s_one,reverse=True)
    s_two = sorted(s_two,reverse=True)
    for i in range(len(s_one)):
        if s_two[i]>s_one[i]:
            return -1
        s+=(s_one[i] - s_two[i])
    return (s+k)

n = int(input())
for i in range (n):
    m,k = list(map(int,input().split()))
    s_one = input().split()
    s_one = [int(x) for x in s_one]
    s_two = input().split()
    s_two = [int(x) for x in s_two]

    if solve_1(s_one,s_two,k)!=-1 and solve_2(s_one,s_two,k)!=-1: print(min((solve_1(s_one,s_two,k),solve_2(s_one,s_two,k))))
    elif solve_1(s_one,s_two,k)!=-1: print(solve_1(s_one,s_two,k))
    elif solve_2(s_one,s_two,k)!=-1: print(solve_2(s_one,s_two,k))
    else: print('-1')
