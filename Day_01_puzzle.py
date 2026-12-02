def get_Input():
    input = 'Day_01_input.txt'
    with open(input) as puzzle_Input:
        txt = puzzle_Input.readlines()
        raw_Input = []
        for line in txt:
            raw_Input.append(line.rstrip('\n'))
        id_List = []
        for id in raw_Input:
            id_List.append(int(id))
        return id_List

def main():
    id_List = get_Input()
    id_Counts = {}
    for id in id_List:
        if id in id_Counts:
            id_Counts[id] += 1
        else:
            id_Counts[id] = 1
    big3 = []
    for i in range(3):
        largest = max(id_Counts, key=id_Counts.get)
        big3.append(largest)
        del(id_Counts[largest])
    small3 = []
    for i in range(3):
        smallest = min(id_Counts, key=id_Counts.get)
        small3.append(smallest)
        del(id_Counts[smallest])
    part1 = big3[0] * big3[1] * big3[2]
    part2 = small3[0] * small3[1] * small3[2]
    print(part1)
    print(part2)

if __name__ == '__main__':
    main()