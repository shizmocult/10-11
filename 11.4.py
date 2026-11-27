def помножити(A, B):
    цифри_A = [int(цифра) for цифра in A[::-1]]
    цифри_B = [int(цифра) for цифра in B[::-1]]

    результат = [0] * (len(цифри_A) + len(цифри_B))

    for i in range(len(цифри_A)):
        for j in range(len(цифри_B)):
            результат[i + j] += цифри_A[i] * цифри_B[j]

    for i in range(len(результат) - 1):
        результат[i + 1] += результат[i] // 10
        результат[i] %= 10

    while len(результат) > 1 and результат[-1] == 0:
        результат.pop()

    return ''.join(map(str, результат[::-1]))


A, B = input().split()

print(помножити(A, B))