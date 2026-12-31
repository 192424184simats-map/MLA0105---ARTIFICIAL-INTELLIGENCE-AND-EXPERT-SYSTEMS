# Program 07: Partially Observable Agent
belief = {"door_open": None, "obstacle": None}
observation = {"door_open": True, "obstacle": False}
for fact, value in observation.items(): belief[fact] = value
action = "Move forward" if belief["door_open"] and not belief["obstacle"] else "Wait and observe"
print("Updated belief state:", belief)
print("Selected action:", action)
