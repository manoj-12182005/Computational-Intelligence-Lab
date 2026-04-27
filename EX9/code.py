def check_val(val, cond_type, target):
    if cond_type == "equal": return val == target
    elif cond_type == "greater": return val > target
    elif cond_type == "less": return val < target
    return False

# 1. SIMPLE PROBABILITY (3 DICE)
def simple_dice_3():
    print("\n--- 3-DICE SUM PROBABILITY ---")
    target = int(input("Enter target sum : "))
    condition = input("Condition (equal / greater / less): ").lower()

    outcomes = [(i, j, k) for i in range(1, 7) for j in range(1, 7) for k in range(1, 7)]
    total = len(outcomes)
    favorable = sum(1 for d1, d2, d3 in outcomes if check_val(d1+d2+d3, condition, target))

    print(f"Total outcomes: {total}")
    print(f"Favorable outcomes: {favorable}")
    print(f"P(Sum {condition} {target}) = {round(favorable/total, 5)}")

# 2. BAYES RULE (3 DICE)
def bayes_dice_3():
    print("\n--- BAYES RULE P(A|B) ---")
    print("Define Event A (Target event)")
    type_a = input("Type (sum / first / second / third): ").lower()
    cond_a = input("Condition (equal / greater / less): ").lower()
    target_a = int(input("Target value: "))

    print("\nDefine Event B (Given condition)")
    type_b = input("Type (sum / first / second / third): ").lower()
    cond_b = input("Condition (equal / greater / less): ").lower()
    target_b = int(input("Target value: "))

    count_B = 0
    count_A_and_B = 0

    for d1 in range(1, 7):
        for d2 in range(1, 7):
            for d3 in range(1, 7):
                sum_v = d1 + d2 + d3
                mapping = {"sum": sum_v, "first": d1, "second": d2, "third": d3}

                if check_val(mapping[type_b], cond_b, target_b):
                    count_B += 1
                    if check_val(mapping[type_a], cond_a, target_a):
                        count_A_and_B += 1

    if count_B == 0:
        print("P(B) is 0. Bayes undefined.")
    else:
        print(f"\nRESULT: P(A|B) = {count_A_and_B} / {count_B} = {round(count_A_and_B/count_B, 5)}")

# 3. JOINT INFERENCE (MANUAL TABLE)
def joint_inference_menu():
    print("\n--- JOINT INFERENCE TABLE ---")
    r = int(input("Rows (A): "))
    c = int(input("Cols (B): "))
    table = [[float(input(f"P(A{i}, B{j}): ")) for j in range(c)] for i in range(r)]

    while True:
        print("\n1. Marginal P(A)\n2. Marginal P(B)\n3. P(A|B)\n4. P(B|A)\n5. Back to Main")
        choice = input("Choice: ")
        if choice == '1':
            for i in range(r): print(f"P(A{i}) = {sum(table[i])}")
        elif choice == '2':
            for j in range(c): print(f"P(B{j}) = {sum(table[i][j] for i in range(r))}")
        elif choice == '3' or choice == '4':
            i, j = int(input("Row i: ")), int(input("Col j: "))
            joint = table[i][j]
            if choice == '3':
                pb = sum(table[x][j] for x in range(r))
                print(f"P(A{i}|B{j}) = {joint/pb if pb != 0 else 'Error'}")
            else:
                pa = sum(table[i])
                print(f"P(B{j}|A{i}) = {joint/pa if pa != 0 else 'Error'}")
        elif choice == '5': break

# MAIN GLOBAL MENU
def main():
    while True:
        print("\n===== 3-DICE PROBABILITY SYSTEM =====")
        print("1. Simple Sum Probability")
        print("2. Conditional Probability (Bayes)")
        print("3. Manual Joint Inference Table")
        print("4. Exit")
        main_choice = input("Select an option: ")

        if main_choice == '1': simple_dice_3()
        elif main_choice == '2': bayes_dice_3()
        elif main_choice == '3': joint_inference_menu()
        elif main_choice == '4': break
        else: print("Invalid entry.")

if __name__ == "__main__":
    main()