import pandas as pd


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        category, value = input().split()
        records.append({
            "category": category,
            "value": value,
        })

    df = pd.DataFrame(records)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    missing_filled = int(df["value"].isna().sum())

    category_means = df.groupby("category")["value"].transform("mean")
    df["value"] = df["value"].fillna(category_means)

    df.to_csv("cleaned_data.csv", index=False)

    final_averages = df.groupby("category")["value"].mean().sort_index()

    print(f"Missing Values Filled: {missing_filled}")
    print("Category Averages:")
    for category, avg in final_averages.items():
        print(f"{category}: {avg:.2f}")


if __name__ == "__main__":
    main()