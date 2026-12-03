import pandas as pd


def main():
    n = int(input().strip())
    rows = []
    for _ in range(n):
        parts = input().split()
        name = parts[0]
        m1, m2, m3 = float(parts[1]), float(parts[2]), float(parts[3])
        attendance = float(parts[4])
        rows.append(
            {
                "name": name,
                "mark1": m1,
                "mark2": m2,
                "mark3": m3,
                "attendance": attendance,
            }
        )

    df = pd.DataFrame(rows)
    df["average"] = df[["mark1", "mark2", "mark3"]].mean(axis=1)

    passed_mask = (
        (df["mark1"] >= 40)
        & (df["mark2"] >= 40)
        & (df["mark3"] >= 40)
        & (df["attendance"] >= 75)
    )
    df["result"] = passed_mask.map({True: "Pass", False: "Fail"})

    class_average = df["average"].mean()
    topper_idx = df["average"].idxmax()
    topper_name = df.loc[topper_idx, "name"]
    pass_count = int(passed_mask.sum())
    failed_names = df.loc[~passed_mask, "name"].tolist()

    report_df = df.copy()
    report_df["average"] = report_df["average"].map(lambda x: f"{x:.2f}")
    report_df.to_csv("student_report.csv", index=False)

    print(f"Class Average: {class_average:.2f}")
    print(f"Topper: {topper_name}")
    print(f"Passed Count: {pass_count}")
    print(f"Failed Students: {' '.join(failed_names) if failed_names else 'None'}")


if __name__ == "__main__":
    main()
