a = "aabcdaabbc"
k = 3
freq = {}
i = 0
for j in range(len(a)):
    freq[a[j]] = freq.get(a[j], 0) + 1
    if (j - i + 1) == k:
        print(len(freq), end=' ')
    elif (j - i + 1) > k:
        freq[a[i]] -= 1
        if freq[a[i]] == 0:
            del freq[a[i]]
        i += 1

        print(len(freq), end=' ')
