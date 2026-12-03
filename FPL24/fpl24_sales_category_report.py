import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        product, category, qty_str, price_str = input().split()
        quantity = int(qty_str)
        price = float(price_str)
        rows.append(
            {
                "product": product,
                "category": category,
                "quantity": quantity,
                "price": price,
            }
        )

    df = pd.DataFrame(rows)
    df["revenue"] = df["quantity"] * df["price"]

    total_revenue = df["revenue"].sum()

    product_rev = df.groupby("product", as_index=False)["revenue"].sum()
    product_rev = product_rev.sort_values(
        by=["revenue", "product"], ascending=[False, True]
    ).reset_index(drop=True)
    top_product = product_rev.loc[0, "product"]

    category_rev = (
        df.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values(by="category", ascending=True)
        .reset_index(drop=True)
    )

    report_df = category_rev.copy()
    report_df["revenue"] = report_df["revenue"].map(lambda x: f"{x:.2f}")
    report_df.to_csv("category_report.csv", index=False)

    print(f"Total Revenue: {total_revenue:.2f}")
    print(f"Top Product: {top_product}")
    print("Category Revenue:")
    for _, row in category_rev.iterrows():
        print(f"{row['category']}: {row['revenue']:.2f}")

    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=category_rev,
        x="category",
        y="revenue",
        order=category_rev["category"].tolist(),
    )
    plt.title("Total Revenue by Category")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig("category_sales.png")
    plt.close()


if __name__ == "__main__":
    main()
