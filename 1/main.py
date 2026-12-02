numeri = {}

with open("1/input.txt", "r") as f1:
    for line in f1:
        line = line.strip()
        numeri[line] = numeri.get(line, 0) + 1

ordered_list = [ int(key) for key,_ in sorted(numeri.items(), key=lambda x: x[1], reverse=True)]

print("★ Highest three:", ordered_list[0] * ordered_list[1] * ordered_list[2])
print("★ Lowest three:", ordered_list[-1] * ordered_list[-2] * ordered_list[-3])