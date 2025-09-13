def num_to_list(num):
    if num<10:
        return [num]
    return num_to_list(num//10) + [num%10]

def recursum(lis):
    if len(lis) == 1:
        return lis[0]
    return lis[0] + recursum(lis[1:])

def check(lis,stap = 1):
    total = recursum((lis))

    if len(lis) == 1:
        print(f"Lucky Number: {lis[0]}")
        return lis[0]
    if total <10:
        print(f"Lucky Number: {total}")
        return 
    print(f"Sum #{stap} : {total}")
    return check(num_to_list(total),stap+1)


inp = input("Enter Input: ")
lis = num_to_list(int(inp))
check(lis)
#print(recursum((lis)))