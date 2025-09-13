def Combination(input_list, answer=[]):
    if not input_list:
        return [answer] if answer else []
    
    first = Combination(input_list[1:],answer+[input_list[0]])
    second = Combination(input_list[1:],answer)

    return first + second
    

inp = list(map(int,input("Enter Input: ").split()))
# list = [5,6]
# ans = [5]
# print(list == ans)
print(f"Output: {Combination(inp)}")