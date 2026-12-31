"""Experiment 1: Smart Home Intelligent Agent"""
sensors = {"temperature": 32, "motion": True, "light": 20}
actions = []

if sensors["temperature"] > 28:
    actions.append("Turn on the fan")
if sensors["motion"] and sensors["light"] < 40:
    actions.append("Turn on the lights")
if not sensors["motion"]:
    actions.append("Activate energy-saving mode")

print("SMART HOME AGENT")
print("Sensor readings:", sensors)
print("Actions:")
for action in actions:
    print("-", action)
