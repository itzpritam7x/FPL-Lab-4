import pandas as pd


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        category, val_str = input().split()
        rows.append({"category": category, "value": val_str})

    df = pd.DataFrame(rows, columns=["category", "value"])
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    missing_count = int(df["value"].isna().sum())
    df["value"] = df["value"].fillna(
        df.groupby("category")["value"].transform("mean")
    )

    df.to_csv("cleaned_data.csv", index=False)

    print(f"Missing Values Filled: {missing_count}")
    print("Category Averages:")
    category_means = df.groupby("category")["value"].mean().sort_index()
    for category, avg in category_means.items():
        print(f"{category}: {avg:.2f}")


if __name__ == "__main__":
    main()
