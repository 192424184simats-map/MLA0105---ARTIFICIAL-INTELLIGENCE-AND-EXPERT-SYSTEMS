# Experiment 1: Intelligent Agent for a Smart Home
def smart_home_agent(temperature, motion, light_level, smoke):
    actions = []
    if smoke:
        actions += ["ALERT: Smoke detected", "Turn on alarm", "Unlock exit doors"]
    else:
        if temperature > 28:
            actions.append("Turn on air conditioner")
        elif temperature < 18:
            actions.append("Turn on heater")
        else:
            actions.append("Temperature is comfortable")
        if motion and light_level < 300:
            actions.append("Turn on lights")
        elif not motion:
            actions.append("Turn off lights")
        if motion:
            actions.append("Someone is at home")
        else:
            actions.append("Home is unoccupied")
    return actions

if __name__ == "__main__":
    print("SMART HOME INTELLIGENT AGENT")
    for action in smart_home_agent(30, True, 120, False):
        print("-", action)
