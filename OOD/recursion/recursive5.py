def fibo(n):
    if n <= 1:
        return n
    return fibo(n - 1) + fibo(n - 2)


def minvalue(level):
    if level == 1:
        return 1
    return ((minvalue(level - 1) * 2) + fibo(level - 1)) // 2


def distribute_weight(w, level):

    a = minvalue(level)
    b = w - a

    if a > b:
        return -1

    left_result = forge_process(a, level)
    right_result = forge_process(b, level)

    if left_result == -1 or right_result == -1:
        return -1
    return left_result + right_result


def forge_process(weight, level):

    level -= 1
    if level == 0:
        return weight

    ck = fibo(level)
    weight = (2 * weight) + 1 - ck

    if weight <= 1:
        return -1

    return distribute_weight(weight, level)


p, w = input("Purity and Weight needed: ").split()
p, w = int(p), int(w)

if p == 1:
    print(f"Total weight of used minerals with Purity 1 : {w}")
else:
    print(f"Total weight of used minerals with Purity 1 : {forge_process(w, p)}")
