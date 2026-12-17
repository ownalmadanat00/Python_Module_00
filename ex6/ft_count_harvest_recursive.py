def ft_count_harvest_recursive() -> None:
    days_count = int(input("Days until harvest:"))

    def current(num: int = 1):
        if num > days_count:
            print("Harvest time!")
            return
        print("Days", num)
        current(num + 1)
    current()
