from collections import deque

def water_jug(cap_a, cap_b, target):
    start = (0, 0)
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        (a, b), path = queue.popleft()
        if a == target or b == target:
            return path
        states = {
            (cap_a, b), (a, cap_b), (0, b), (a, 0),
            (a-min(a, cap_b-b), b+min(a, cap_b-b)),
            (a+min(b, cap_a-a), b-min(b, cap_a-a))
        }
        for state in states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path+[state]))
    return None

print("WATER JUG SOLUTION")
for i, state in enumerate(water_jug(4, 3, 2)):
    print(f"Step {i}: Jug A={state[0]}L, Jug B={state[1]}L")
