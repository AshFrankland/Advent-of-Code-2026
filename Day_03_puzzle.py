from pprint import pprint

def get_Input():
    input = 'test_input.txt'
    #input = 'Day_03_input.txt'
    with open(input) as puzzle_Input:
        txt = puzzle_Input.readlines()
        raw_Input = []
        for line in txt:
            raw_Input.append(line.rstrip('\n'))
        map_Size = len(raw_Input)
        tree_Pos = set()
        for y in range(len(raw_Input)):
            for x in range(len(raw_Input[0])):
                if raw_Input[y][x] == '#':
                    tree_Pos.add((x,y))
        return tree_Pos, map_Size

def main():
    print(get_Input())
    tree_Pos, map_Size = get_Input()
    sqr_Count = 0

if __name__ == '__main__':
    main()