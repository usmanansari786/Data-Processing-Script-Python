import csv

def read_and_clean_csv(filename):
    cleaned_data = []

    with open(filename, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                value = float(row["value"])
                cleaned_data.append(value)
            except (ValueError, KeyError):
                continue

    return cleaned_data

def calculate_metrics(data):
    average = sum(data) / len(data)
    minimum = min(data)
    maximum = max(data)

    return average, minimum, maximum

if __name__ == "__main__":
    data = read_and_clean_csv("data.csv")

    if data:
        avg, low, high = calculate_metrics(data)
        print(f"Average: {avg}")
        print(f"Min: {low}")
        print(f"Max: {high}")
    else:
        print("No valid data found.")
