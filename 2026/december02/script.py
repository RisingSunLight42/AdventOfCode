
with open("./input.txt", 'r', encoding='utf-8') as file:
    word = [line.rstrip() for line in file][0]
    letters = [letter for letter in word]


def cal_travel(ltrs):
    current_idx = 0
    dist_travel = 0
    indexes = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    for l in ltrs:
        if indexes[l] <= current_idx:
            dist_travel += indexes[l] + 6 - current_idx
        else:
            dist_travel += indexes[l] - current_idx
        current_idx = indexes[l]
    return dist_travel

# Part one
def part_one(ltrs):
    print(cal_travel(ltrs))



# Part two
def part_two(ltrs):
    reconstructed_input = []
    for _ in range(ltrs.count("r")):
        reconstructed_input.append("r")
    for _ in range(ltrs.count("v")):
        reconstructed_input.append("v")
    for _ in range(ltrs.count("b")):
        reconstructed_input.append("b")
    for _ in range(ltrs.count("g")):
        reconstructed_input.append("g")
    for _ in range(ltrs.count("o")):
        reconstructed_input.append("o")
    print(cal_travel(reconstructed_input))

part_one(letters)
part_two(letters)
