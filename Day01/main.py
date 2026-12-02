from collections import Counter

def part1(num):
    value1, value2, value3 = 0, 0, 0
    key1, key2, key3 = 0, 0, 0
    for key, value in num.items():
        if(value > value1 and value > value2 and value > value3):
            value1, value2, value3 = value, value1, value2
            key1, key2, key3 = key, key1, key2
        elif(value > value2 and value > value3):
            value2, value3 = value, value2
            key2, key3 = key, key2
        elif(value > value3):
            value3 = value
            key3 = key
        
    return(int(key1)*int(key2)*int(key3))
    pass


def part2(num):
    entries = iter(num.items())
    key1, value1 = next(entries)
    key2, value2 = next(entries)
    key3, value3 = next(entries)
    for key, value in num.items():
        if(value < value1 and value < value2 and value < value3):
            value1, value2, value3 = value, value1, value2
            key1, key2, key3 = key, key1, key2
        elif(value < value2 and value < value3):
            value2, value3 = value, value2
            key2, key3 = key, key2
        elif(value < value3):
            value3 = value
            key3 = key

    return(int(key1)*int(key2)*int(key3))
    pass


with open("input.txt", "r") as file:
    data = file.read().splitlines()
    
num = Counter(data)

print("Part 1:", part1(num))
print("Part 2:", part2(num))