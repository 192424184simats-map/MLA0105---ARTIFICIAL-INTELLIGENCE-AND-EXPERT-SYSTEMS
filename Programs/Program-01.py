def smart_home_agent(temperature, motion, light_level, smoke):
    actions = []
    if smoke:
        actions.append("ALERT: Smoke detected - activate alarm")
    if temperature > 28:
        actions.append("Turn ON air conditioner")
    elif temperature < 18:
        actions.append("Turn ON heater")
    else:
        actions.append("Temperature is comfortable")
    if motion and light_level < 40:
        actions.append("Turn ON lights")
    elif not motion:
        actions.append("Turn OFF lights")
    else:
        actions.append("Lighting is sufficient")
    return actions

print("SMART HOME AGENT")
for action in smart_home_agent(30, True, 20, False):
    print("-", action)
