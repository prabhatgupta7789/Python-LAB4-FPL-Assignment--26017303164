import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    n = int(input().strip())
    if not (2 <= n <= 50):
        print("Invalid Input")
        return

    records = []
    for _ in range(n):
        label, sales = input().split()
        records.append({
            "Label": label,
            "Sales": float(sales),
        })

    df = pd.DataFrame(records)

    # Matplotlib line chart (preserves input order)
    plt.figure(figsize=(8, 5))
    plt.plot(df["Label"], df["Sales"], marker="o", linewidth=2)
    plt.title("Sales Trend (Line Chart)")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("sales_line.png")
    plt.close()

    # Seaborn bar chart (preserves input order)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="Label", y="Sales")
    plt.title("Sales Comparison (Bar Chart)")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_bar.png")
    plt.close()

    total_sales = df["Sales"].sum()
    idx_max = df["Sales"].idxmax()  # Selects the first occurrence on a tie
    highest_label = df.loc[idx_max, "Label"]
    highest_sales = df.loc[idx_max, "Sales"]

    print(f"Total Sales: {total_sales:.2f}")
    print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")


if __name__ == "__main__":
    main()