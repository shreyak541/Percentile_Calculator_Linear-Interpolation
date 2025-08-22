def calculate_percentile(data, percentile):
    sorted_data = sorted(data)
    n = len(sorted_data)
    rank = (percentile / 100) * (n - 1)

    lower_index = int(rank)
    upper_index = lower_index + 1

    if upper_index >= n:
        return sorted_data[lower_index]

    weight = rank - lower_index
    return sorted_data[lower_index] * (1 - weight) + sorted_data[upper_index] * weight

print("     Percentile Calculator (Linear Interpolation Method)    ")
print("------------------------------------------------------------")

raw_data = input("\nEnter numbers separated by spaces: ")
data = list(map(float, raw_data.split()))

raw_p = input("Enter percentiles (e.g., 25 50 75): ")
percentiles = list(map(float, raw_p.split()))

print("\nData (sorted):", sorted(data))

for p in percentiles:
    custom_val = calculate_percentile(data, p)
    print(f"{p}th Percentile → {custom_val:.2f}")
