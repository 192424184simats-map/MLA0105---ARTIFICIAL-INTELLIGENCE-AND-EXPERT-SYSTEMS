"""Experiment 3: Monkey and Banana Problem"""
state = {"monkey": "door", "box": "corner", "on_box": False, "banana": False}
steps = ["Move to the box", "Push the box under the bananas",
         "Climb onto the box", "Grasp the bananas"]
for step in steps:
    print(step)
state.update(monkey="middle", box="middle", on_box=True, banana=True)
print("Goal achieved:", state["banana"])
