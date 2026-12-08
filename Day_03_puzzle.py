def get_Input():
    input = 'Day_03_input.txt'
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
    tree_Pos, map_Size = get_Input()
    part1 = 0
    for tree in tree_Pos:
        for x in range(1, map_Size - tree[0]):
            if (tree[0] + x, tree[1]) in tree_Pos \
                and (tree[0], tree[1] + x) in tree_Pos \
                and (tree[0] + x, tree[1] + x) in tree_Pos:
                part1 += 1
    print(part1)
    part2 = 0
    for tree1 in tree_Pos:
        for tree2 in tree_Pos:
            if tree1 != tree2:
                if ((tree1[0] + tree2[0] + (tree2[1] - tree1[1]))/2, (tree1[1] + tree2[1] - (tree2[0] - tree1[0]))/2) in tree_Pos \
                and ((tree1[0] + tree2[0] - (tree2[1] - tree1[1]))/2, (tree1[1] + tree2[1] + (tree2[0] - tree1[0]))/2) in tree_Pos:
                    part2 += 1
    print(part2 // 4)

if __name__ == '__main__':
    main()