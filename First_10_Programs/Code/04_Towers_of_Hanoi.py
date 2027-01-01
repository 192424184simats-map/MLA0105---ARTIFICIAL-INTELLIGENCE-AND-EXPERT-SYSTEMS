# Experiment 4: Towers of Hanoi using recursion
def hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    hanoi(n - 1, auxiliary, source, destination)

if __name__ == "__main__":
    disks = 3
    print(f"TOWERS OF HANOI ({disks} disks)")
    hanoi(disks, "A", "B", "C")
