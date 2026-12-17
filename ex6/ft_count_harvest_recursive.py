def ft_count_harvest_recursive() -> None:
    def count(day: int, last: int) -> None:
        if day > last:
            print("Harvest time!")
            return
        print(f"Day {day}")
        count(day + 1, last)

    count(1, int(input("Days until harvest: ")))
