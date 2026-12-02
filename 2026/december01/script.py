from collections import Counter

with open("./input.txt", 'r', encoding='utf-8') as file:
    input = [int(element.strip()) for element in file]


# Part one
def part_one():
    nb = 0
    for element in Counter(input).most_common(3):
        if nb == 0:
            nb = element[0]
        else:
            nb *= element[0]
    print(nb)

# Part two
def part_two():
    most_commons = Counter(input).most_common()
    print(most_commons[-1][0] * most_commons[-2][0] * most_commons[-3][0])

part_one()
part_two()
