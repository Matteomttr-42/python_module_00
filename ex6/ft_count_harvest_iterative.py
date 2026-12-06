def ft_count_harvest_iterative() -> None:
    time: int = 0
    time = int(input("Days until harvest: "))
    for i in range(time):
        print(f"Day {i + 1}")
    print("Harvest time!")
