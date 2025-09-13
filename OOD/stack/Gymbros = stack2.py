def combinations_with_replacement(items, r):
    if r == 0:
        return [[]]
    
    result = []
    
    def backtrack(start_index, current_combination):
        if len(current_combination) == r:
            result.append(current_combination[:])
            return
        
        for i in range(start_index, len(items)):
            current_combination.append(items[i])
            backtrack(i, current_combination)
            current_combination.pop() 
    
    backtrack(0, [])
    return result

def find_weight_combination(target_weight, base_weight, available_weights):
    for r in range(1, 6):
        for combo in combinations_with_replacement(available_weights, r):
            if sum(combo) + base_weight == target_weight:
                return list(combo)
    return []

def shift_weight(cur_weight_com, target_weight_com):
    PO_output = []
    PU_output = []
    # print(f"Current weight combination: {cur_weight_com}")
    # print(f"Target weight combination: {target_weight_com}")
    if len(cur_weight_com) > 0 and len(target_weight_com) > 0:
        for i in range(1, len(cur_weight_com)+1):
            # print(cur_weight_com[-i], target_weight_com[-i])
            if cur_weight_com[-i] != target_weight_com[-i]:

                # print(i, len(cur_weight_com), len(target_weight_com))
                
                for j in range(len(cur_weight_com) - i + 1):
                    # print(j, cur_weight_com[j])
                    # print(len(cur_weight_com) - i)
                    PO_output.append(f"PO:{cur_weight_com[j]}")

                for j in range(i, len(target_weight_com)+1):
                    # print(-j, target_weight_com[-j])
                    PU_output.append(f"PU:{target_weight_com[-j]}")
                break

        if len(target_weight_com) > len(cur_weight_com) and len(PU_output) == 0:
            for j in range(len(cur_weight_com)+1, len(target_weight_com)+1):
                PU_output.append(f"PU:{target_weight_com[-j]}")

    elif len(target_weight_com) > 0:
        for j in range(1, len(target_weight_com)+1):
            PU_output.append(f"PU:{target_weight_com[-j]}")

    elif len(cur_weight_com) > 0 and len(target_weight_com) == 0:
        for j in range(len(cur_weight_com)):
            PO_output.append(f"PO:{cur_weight_com[j]}")
    
    # else:
    #     return None
    
    return PO_output, PU_output

def left_bar(combination):
    output = ""
    empty = 5 - len(combination)
    for i in range(empty):
        output += "-"
    for weight in combination:
        output += f"[{weight}]"
    return output

def right_bar(combination):
    output = ""
    empty = 5 - len(combination)
    combination.reverse()
    for weight in combination:
        output += f"[{weight}]"
    for i in range(empty):
        output += "-"
    return output



base = 20
available_weight = [1.25, 2.5, 5, 10, 15, 20, 25]
usr_weight = input("Enter needed weight(s): ").split()
current_weight = []

for weight in usr_weight:
    ori_weight = weight
    if float(weight) % 2 != 0:
        weight = float(weight)
    op_str = ""
    weight_op = []
    # print(f"Weight needed: {weight}")
    weight_combination = find_weight_combination(float(weight)/2, base/2, available_weight)
    weught_combination = sorted(weight_combination)
    if weight_combination == [] and weight != "20":
        print(f"It's impossible to achieve the weight you want({ori_weight}).")
        break
    # print(f"Current weight combination: {current_weight}")
    # print(f"Target weight combination: {weight_combination}")
    PO, PU = shift_weight(current_weight, weight_combination)
    # print(shift_weight(current_weight, weight_combination))
    
    current_weight = weight_combination.copy()
    if len(PO) > 0:
        for w in range(len(PO)):
            weight_op.append(PO[w])
    if len(PU) > 0:
        for w in range(len(PU)):
            # print(PU[-w])
            weight_op.append(PU[w])
    if len(weight_op) > 0:
        for op in weight_op:
            op_str += op + " "
        op_str += "=> "

    l = left_bar(weight_combination)
    r = right_bar(weight_combination)
    
    print(f"{op_str}{l}|======|{r} => {(weight)} KG.")