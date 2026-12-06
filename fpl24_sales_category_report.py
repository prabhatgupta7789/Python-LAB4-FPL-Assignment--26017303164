import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        product, category, quantity, price = input().split()
        records.append({
            "Product": product,
            "Category": category,
            "Quantity": int(quantity),
            "UnitPrice": float(price),
        })

    df = pd.DataFrame(records)
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    total_revenue = df["Revenue"].sum()

    # groupby sorts keys alphabetically by default, so idxmax breaks ties alphabetically
    product_revenue = df.groupby("Product", sort=True)["Revenue"].sum()
    top_product = product_revenue.idxmax()
    top_product_revenue = product_revenue.max()

    category_summary = (
        df.groupby("Category", sort=True)["Revenue"]
        .sum()
        .reset_index()
    )

    csv_summary = category_summary.copy()
    csv_summary["Revenue"] = csv_summary["Revenue"].map(lambda x: f"{x:.2f}")
    csv_summary.to_csv("category_report.csv", index=False)

    plt.figure(figsize=(8, 5))
    sns.barplot(data=category_summary, x="Category", y="Revenue")
    plt.title("Category-wise Revenue")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("category_sales.png")
    plt.close()

    print(f"Total Revenue: {total_revenue:.2f}")
    print(f"Top Product: {top_product} ({top_product_revenue:.2f})")
    print("Category Revenue:")
    for _, row in category_summary.iterrows():
        print(f"{row['Category']}: {row['Revenue']:.2f}")


if __name__ == "__main__":
    main()