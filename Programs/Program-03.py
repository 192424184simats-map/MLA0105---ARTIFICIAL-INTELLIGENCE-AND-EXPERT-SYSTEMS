def monkey_banana():
    actions = ["Move to the box", "Push the box under the bananas",
               "Climb onto the box", "Grab the bananas"]
    print("MONKEY AND BANANA PLAN")
    for i, action in enumerate(actions, 1):
        print(f"{i}. {action}")
    print("Goal achieved: Monkey has the bananas!")

monkey_banana()
