n = int(input())
for i in range (n):
    s = 0 #сумма продуктивности максимальная
    m,k = list(map(int,input().split()))
    cof = input().split() #коэффициенты продуктивности в день
    cof = [int(x) for x in cof]
    mot = input().split() #мотивационные посты
    mot = [int(x) for x in mot]
    s = sum(cof)

    import itertools

    for variant in itertools.permutations(mot):

        for j in range(k):
            for p in range(variant[j]):
                cof[p] = cof[p] * (-1)
            s = max(s, sum(cof))
    print(s)
