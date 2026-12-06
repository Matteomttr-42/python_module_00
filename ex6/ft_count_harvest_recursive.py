def ft_count_harvest_recursive() -> None:
    time: int = 0
    time = int(input("Days until harvest: "))

    def recursive_time(days: int) -> None:
        if (days > time):
            print("Harvest time!")
        else:
            print(f"Days: {days}")
            recursive_time(days + 1)
    recursive_time(1)
