s = "None"


def longest_substring(s):
    n = len(s)

    res = 0

    for i in range(n):
        seen = set()
        seen.add(s[i])
        count = 1
        for j in range(i + 1, n):
            if s[j] not in seen:
                count += 1
                seen.add(s[j])
        res = max(res, count)

    return res


def frequency(s):
    freq = {}

    s = s.split(' ')

    for word in s:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    for key, value in freq.items():

        if value > 1:
            print(key, value)


print(frequency(s))
