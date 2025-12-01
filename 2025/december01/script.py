
with open("./input.txt", 'r', encoding='utf-8') as file:
    values = [(-1 if line[0] == "L" else 1) * int(line[1:].strip()) for line in file.readlines()]

# Part one
def part_one():
    score = 0
    dial_val = 50
    for value in values:
        dial_val += value
        dial_val %= 100
        if dial_val == 0:
            score += 1
    print(f"Part one: {score}")


# Part two
def part_two():
    score = 0
    dial_val = 50
    for value in values:
        prev_val = dial_val
        dial_val += value
        if dial_val >= 100:
            score += dial_val // 100
        elif dial_val <= 0:
            score += dial_val // -100 + 1
            if prev_val == 0:
                score -= 1
        dial_val %= 100
    print(f"Part two: {score}")


part_one()
part_two()