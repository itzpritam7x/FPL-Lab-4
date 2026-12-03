import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        label, sales_str = input().split()
        rows.append({"label": label, "sales": float(sales_str)})

    df = pd.DataFrame(rows, columns=["label", "sales"])

    total_sales = df["sales"].sum()
    top_idx = df["sales"].idxmax()
    top_label = df.loc[top_idx, "label"]

    print(f"Total Sales: {total_sales:.2f}")
    print(f"Highest Sales Label: {top_label}")

    plt.figure(figsize=(8, 5))
    plt.plot(df["label"], df["sales"], marker="o", linewidth=2, color="steelblue")
    plt.title("Sales Trend Across Labels")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_line.png")
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="label", y="sales", order=df["label"].tolist())
    plt.title("Sales Comparison by Label")
    plt.xlabel("Label")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig("sales_bar.png")
    plt.close()


if __name__ == "__main__":
    main()
