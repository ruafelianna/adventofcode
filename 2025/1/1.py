with open("input") as fd:
    input = fd.read().strip().split("\n")

position = 50
count_0 = 0

for rotation in input:
    rotation_number = int(rotation[1:])
    if rotation[0] == "L":
        position -= rotation_number
    else:
        position += rotation_number
    position %= 100
    count_0 += int(position == 0)

print(count_0)
