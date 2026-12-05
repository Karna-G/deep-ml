def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    
    if len(a[0]) != len(b):
        return -1

    prod = 0
    c = [[] for _ in range(len(a))]

    for i in range(len(a)):
        for j in range(len(a[0])):
            for k in range(len(b[0])):
                prod += a[i][k] * b[k][j]
            c[i].append(prod)
            prod = 0
    return c