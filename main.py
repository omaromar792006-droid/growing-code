
from ft_hello_garden import ft_hello_garden
from ft_garden_name import ft_garden_name
from ft_plot_area import ft_plot_area
from ft_harvest_total import ft_harvest_total
from ft_plant_age import ft_plant_age
from ft_water_reminder import ft_water_reminder
from ft_count_harvest_iterative import ft_count_harvest_iterative
from ft_count_harvest_recursive import ft_count_harvest_recursive
from ft_seed_inventory import ft_seed_inventory


def main():
    print("Exercise 0")
    ft_hello_garden()

    print("\nExercise 1")
    ft_garden_name()

    print("\nExercise 2")
    ft_plot_area()

    print("\nExercise 3")
    ft_harvest_total()

    print("\nExercise 4")
    ft_plant_age()

    print("\nExercise 5")
    ft_water_reminder()

    print("\nExercise 6 - Iterative")
    ft_count_harvest_iterative()

    print("\nExercise 6 - Recursive")
    days = int(input("Days until harvest: "))
    ft_count_harvest_recursive(days, 1)

    print("\nExercise 7")
    ft_seed_inventory("tomato", 15, "packets")


if __name__ == "__main__":
    main()
