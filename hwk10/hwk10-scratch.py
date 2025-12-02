


def permutations(goal, wood):
    ans = []
    def recurse(remaining, index, current):
        if remaining == 0:
            ans.append(list(current))
        else:
            for i in range (index, len(wood)):
                piece = wood[i]
                if piece <= remaining:
                    current.append(piece)
                    recurse(remaining - piece, i, current)
                    current.pop()
    recurse(goal, 0, [])
    return ans

wood  = [1, 2, 4, 6, 8, 10, 12]
cash = [1, 2, 5, 10, 20, 50, 100]
money = [.25, 1.45, 3.58, 4.40, 5.18, 6.58, 8.28]
p = permutations(12, cash)
print(f"{len(p)} choices")
ans = []
for i, option in enumerate(p):
    price = 0
    for j in option:
        for k in range(len(cash)):
            if cash[k] == j:
               break 
        price += money[k]
    ans.append((option, price))
    print(f"{option}")
max = ans[0]
for o in ans:
    if o[1] > max[1]:
        max = o
print(f"best deal: {max}")
