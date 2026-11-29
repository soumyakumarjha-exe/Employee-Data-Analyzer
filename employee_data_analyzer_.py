import os
import pandas as pd
import matplotlib.pyplot as plt


def fmt_num(val):
    """Format whole numbers without .0 and decimals to 2 places."""
    num = float(val)
    return str(int(num)) if num.is_integer() else f"{num:.2f}"


def load_and_clean_data(filepath="employees.csv"):
    """Load CSV, remove duplicates, and fill missing salaries with the mean."""
    if not os.path.exists(filepath):
        print(f"Error: '{filepath}' not found.")
        return None

    try:
        df = pd.read_csv(filepath)
    except Exception:
        print(f"Error: Could not read '{filepath}'.")
        return None

    report = []  # saves the cleaning messages so they can be shown again

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Step 1: Remove duplicate rows
    dup_count = df.duplicated().sum()
    if dup_count > 0:
        df = df.drop_duplicates().copy()
        report.append(f"Duplicates removed: {dup_count}")

    # Step 2: Convert Salary to numbers and fill blank values with the mean
    df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
    missing_count = df['Salary'].isna().sum()
    if missing_count > 0:
        mean_val = df['Salary'].mean()
        df['Salary'] = df['Salary'].fillna(mean_val)
        report.append(f"Missing Salary filled with mean: {mean_val:.2f}")

    if dup_count > 0 or missing_count > 0:
        report.append(f"Cleaned rows: {len(df)}")

    for line in report:
        print(line)
    df.attrs["cleaning_report"] = report
    return df


def show_summary(df):
    """Option 1: Print overall payroll summary."""
    total_emp = len(df)
    avg_sal = df['Salary'].mean()
    total_payroll = fmt_num(df['Salary'].sum())

    highest = df.loc[df['Salary'].idxmax()]
    print(f"Employees: {total_emp} | Average salary: {avg_sal:.2f}")
    print(f"Highest paid: {highest['Name']} ({fmt_num(highest['Salary'])})")
    print(f"Total payroll: {total_payroll}")


def department_and_filter(df, limit=None, show_chart=True):
    """Option 2: Show department averages, filter by salary, and plot chart."""
    for dept, group in df.groupby('Department', sort=False):
        count = len(group)
        word = "employees" if count > 1 else "employee"
        print(f"{dept}: {count} {word} | Avg salary: {group['Salary'].mean():.2f}")

    if limit is None:
        val = input("Enter salary limit: ").strip()
        try:
            limit = float(val) if val else 45000.0
        except ValueError:
            print("Invalid number. Using default: 45000")
            limit = 45000.0

    above = df[df['Salary'] > limit]
    if above.empty:
        print(f"Above {fmt_num(limit)}: None")
    else:
        names = [f"{r['Name']} ({fmt_num(r['Salary'])})" for _, r in above.iterrows()]
        print(f"Above {fmt_num(limit)}: " + " | ".join(names))

    if show_chart:
        plot_chart(df)


def plot_chart(df, block=True, save_path=None):
    """Draw a bar chart of Department-wise Average Salary."""
    dept_avg = df.groupby('Department', sort=False)['Salary'].mean()

    plt.figure(figsize=(6.4, 4.8))
    plt.bar(dept_avg.index, dept_avg.values, color='steelblue', edgecolor='black')
    plt.title('Department-wise Average Salary')
    plt.xlabel('Department')
    plt.ylabel('Average Salary')
    plt.tight_layout()

    if save_path:
        try:
            plt.savefig(save_path)
        except OSError:
            pass  # Prevents crash if OneDrive blocks file saving

    print("Bar chart 'Department-wise Average Salary' displayed")
    if block:
        plt.show()
    plt.close()


def main():
    df = load_and_clean_data("employees.csv")
    if df is None:
        return

    while True:
        print("\n--- Menu ---")
        print("1. Summary")
        print("2. Department & Filter")
        print("3. Exit")

        choice = input("Enter choice: ").strip()
        if choice == '1':
            for line in df.attrs.get("cleaning_report", []):
                print(line)
            show_summary(df)
        elif choice == '2':
            department_and_filter(df)
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()