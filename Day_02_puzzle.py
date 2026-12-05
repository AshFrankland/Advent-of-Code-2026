def get_Input():
    input = 'Day_02_input.txt'
    with open(input) as puzzle_Input:
        txt = puzzle_Input.readlines()
        raw_Input = ['r']
        for line in txt:
            for char in line:
                raw_Input.append(char)
        return raw_Input

def find_distance(program):
    point_Gaps = {
        'r': {'o': 1,'y': 2,'g': 3,'b': 4,'v': 5,'r': 6},
        'o': {'y': 1,'g': 2,'b': 3,'v': 4,'r': 5,'o': 6},
        'y': {'g': 1,'b': 2,'v': 3,'r': 4,'o': 5,'y': 6},
        'g': {'b': 1,'v': 2,'r': 3,'o': 4,'y': 5,'g': 6},
        'b': {'v': 1,'r': 2,'o': 3,'y': 4,'g': 5,'b': 6},
        'v': {'r': 1,'o': 2,'y': 3,'g': 4,'b': 5,'v': 6}
    }
    distance = 0
    for waypoint in range(len(program) - 1):
        distance += point_Gaps[program[waypoint]][program[waypoint + 1]]
    return distance

def main():
    program = get_Input()
    part1 = find_distance(program)
    print(part1)
    waypoints = ['r','v','b','g','y','o']
    long_Program = []
    for point in waypoints:
        count = program.count(point)
        for i in range(count):
            long_Program.append(point)
    part2 = find_distance(long_Program)
    print(part2)

if __name__ == '__main__':
    main()