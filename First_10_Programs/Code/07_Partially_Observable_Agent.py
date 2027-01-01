# Experiment 7: Agent in a partially observable environment
def cautious_agent(observations):
    # Unknown values are not treated as facts; the agent requests more sensing.
    if observations.get("obstacle") is None:
        return "Sense environment: obstacle status unknown"
    if observations["obstacle"]:
        return "Obstacle detected: turn right"
    if observations.get("goal_visible") is None:
        return "Move cautiously and scan for the goal"
    if observations["goal_visible"]:
        return "Goal visible: move forward"
    return "No obstacle: move forward and observe again"

if __name__ == "__main__":
    print("PARTIALLY OBSERVABLE ENVIRONMENT")
    for data in [{"obstacle": None}, {"obstacle": True},
                 {"obstacle": False, "goal_visible": True}]:
        print("Observation:", data)
        print("Agent action:", cautious_agent(data))
