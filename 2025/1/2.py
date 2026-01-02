with open("input") as fd:
    input = fd.read().strip().split("\n")

position = 50
count_0 = 0

for rotation in input:
    rotation_number = int(rotation[1:])
    if rotation[0] == "L":
        if position != 0 and rotation_number > position:
            count_0 += 1

        position -= rotation_number
    else:
        position += rotation_number
    count_0 += int(position == 0)
    count_0 += abs(position) // 100
    position %= 100

print(count_0)
