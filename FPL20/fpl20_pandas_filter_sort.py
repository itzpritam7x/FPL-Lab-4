import pandas as pd


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        parts = input().split()
        name = parts[0]
        marks = float(parts[1])
        attendance = float(parts[2])
        rows.append({"name": name, "marks": marks, "attendance": attendance})

    df = pd.DataFrame(rows, columns=["name", "marks", "attendance"])
    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
    else:
        eligible = eligible.sort_values(
            by=["marks", "name"], ascending=[False, True]
        ).reset_index(drop=True)
        print("Eligible Students:")
        print(eligible.to_string(index=False))
        print(f"Total Eligible: {len(eligible)}")


if __name__ == "__main__":
    main()
