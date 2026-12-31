def search_agent(observations):
    belief = {"A":"unknown", "B":"unknown", "C":"unknown"}
    for location, observation in observations:
        belief[location] = observation
        print(f"Observed {location}: {observation}")
        if observation == "goal":
            print("Goal found at", location)
            return location, belief
    print("Goal not yet observed; continue searching.")
    return None, belief

print("PARTIALLY OBSERVABLE SEARCH")
goal, belief = search_agent([("A","empty"), ("B","blocked"), ("C","goal")])
print("Final belief state:", belief)
