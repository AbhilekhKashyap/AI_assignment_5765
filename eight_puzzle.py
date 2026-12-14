# 8-Puzzle using A* Search Algorithm

import heapq

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def heuristic(state):
    # Manhattan distance
    distance = 0

    for i in range(9):
        value = state[i]

        if value != 0:
            goal_position = value - 1
            current_row, current_col = divmod(i, 3)
            goal_row, goal_col = divmod(goal_position, 3)

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)

    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_position = new_row * 3 + new_col
            new_state = list(state)

            new_state[zero], new_state[new_position] = (
                new_state[new_position], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


def print_state(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])
    print()


def solve(start):
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic(start), 0, start, [start]))

    visited = set()

    while priority_queue:
        f, cost, state, path = heapq.heappop(priority_queue)

        if state == goal:
            return path

        if state in visited:
            continue

        visited.add(state)

        for next_state in get_neighbors(state):
            if next_state not in visited:
                new_cost = cost + 1
                new_f = new_cost + heuristic(next_state)

                heapq.heappush(
                    priority_queue,
                    (new_f, new_cost, next_state, path + [next_state])
                )

    return None


print("Enter the puzzle row by row (use 0 for the blank space):")
numbers = []

for row in range(3):
    numbers.extend(map(int, input().split()))

start = tuple(numbers)

if len(start) != 9 or set(start) != set(range(9)):
    print("Invalid input. Enter each number from 0 to 8 exactly once.")
else:
    solution = solve(start)

    if solution:
        print("\nSolution found in", len(solution) - 1, "moves:")
        for step, state in enumerate(solution):
            print("Step", step)
            print_state(state)
    else:
        print("No solution found.")
