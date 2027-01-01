# Experiment 3: Monkey and Banana Problem
def solve_monkey_banana():
    actions = [
        "Monkey walks to the box",
        "Monkey pushes the box under the bananas",
        "Monkey climbs onto the box",
        "Monkey grasps the bananas"
    ]
    print("MONKEY AND BANANA PROBLEM")
    for step, action in enumerate(actions, 1):
        print(f"Step {step}: {action}")
    print("Goal achieved: Monkey has the bananas.")

if __name__ == "__main__":
    solve_monkey_banana()
