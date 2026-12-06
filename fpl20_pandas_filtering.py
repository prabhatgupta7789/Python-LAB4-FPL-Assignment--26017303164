import pandas as pd


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        name, marks, attendance = input().split()
        records.append({
            "Name": name,
            "Marks": marks,
            "Attendance": attendance,
        })

    df = pd.DataFrame(records)
    df["Marks"] = pd.to_numeric(df["Marks"])
    df["Attendance"] = pd.to_numeric(df["Attendance"])

    eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

    if eligible.empty:
        print("No Eligible Students")
    else:
        eligible = eligible.sort_values(by=["Marks", "Name"], ascending=[False, True])
        print(eligible.to_string(index=False))
        print(f"Total Eligible Students: {len(eligible)}")


if __name__ == "__main__":
    main()