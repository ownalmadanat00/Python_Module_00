def ft_water_reminder():
    count = int(input("Days since last watering:"))
    if count > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
