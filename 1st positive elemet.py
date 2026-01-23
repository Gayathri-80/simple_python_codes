a = [70, -74, 106, -86, 108, -68, 50, -90, 93, -93, 93, -93]
k = 3
q = []   
i = 0
for j in range(0, len(a)):
    if a[j] > 0:
        q.append(a[j])
    if (j - i + 1) == k:
        if len(q) > 0:
            print(q[0], end=' ')
        else:
            print(0, end=' ')
    elif (j - i + 1) > k:
        if len(q) > 0 and a[i] == q[0]:
            q.pop(0)
        i = i + 1

        if len(q) > 0:
            print(q[0], end=' ')
        else:
            print(0, end=' ')
