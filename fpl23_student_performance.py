import pandas as pd


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        name, m1, m2, m3, attendance = input().split()
        records.append({
            "Name": name,
            "Mark1": m1,
            "Mark2": m2,
            "Mark3": m3,
            "Attendance": attendance,
        })

    df = pd.DataFrame(records)
    for col in ["Mark1", "Mark2", "Mark3", "Attendance"]:
        df[col] = pd.to_numeric(df[col])

    # Keep averages unrounded for comparisons and class average
    df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

    passed_mask = (
        (df["Mark1"] >= 40)
        & (df["Mark2"] >= 40)
        & (df["Mark3"] >= 40)
        & (df["Attendance"] >= 75)
    )
    df["Result"] = passed_mask.map({True: "Pass", False: "Fail"})

    class_average = df["Average"].mean()
    topper_idx = df["Average"].idxmax()  # Selects the first student on a tie
    topper_name = df.loc[topper_idx, "Name"]
    topper_avg = df.loc[topper_idx, "Average"]

    pass_count = int(passed_mask.sum())
    failed_names = df.loc[~passed_mask, "Name"].tolist()

    report_df = df.copy()
    report_df["Average"] = report_df["Average"].map(lambda x: f"{x:.2f}")
    report_df.to_csv("student_report.csv", index=False)

    print(f"Class Average: {class_average:.2f}")
    print(f"Topper: {topper_name} ({topper_avg:.2f})")
    print(f"Students Passed: {pass_count}")
    if failed_names:
        print(f"Students Failed: {', '.join(failed_names)}")
    else:
        print("Students Failed: None")


if __name__ == "__main__":
    main()