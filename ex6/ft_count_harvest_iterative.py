def ft_count_harvest_iterative() -> None:
    days_count = int(input("Days until harvest:"))

    for days_count in range(1, days_count + 1):
        print("Day", days_count)
    print("Harvest time!")
