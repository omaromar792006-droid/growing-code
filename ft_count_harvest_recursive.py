def ft_count_harvest_recursive(x,i):
    if (i <= x):
        print(f"Day{i}")
        ft_count_harvest_recursive(x,i+1)
    else:
        print("Harvest time!")
