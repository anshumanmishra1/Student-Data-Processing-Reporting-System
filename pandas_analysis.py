
import pandas as pd


# 1. Assign grades to students
def assign_grades(df):
    """Calculate total, average and grades for students."""

    df = df.copy()

    subjects = ["maths", "science", "english"]

    df["total"] = df[subjects].sum(axis=1)
    df["average"] = df[subjects].mean(axis=1)

    def get_grade(marks):
        if marks >= 90:
            return "A"
        elif marks >= 80:
            return "B"
        elif marks >= 70:
            return "C"
        elif marks >= 60:
            return "D"
        else:
            return "F"

    df["grade"] = df["average"].apply(get_grade)

    return df


# 2. DataFrame analysis
def dataframe_analysis(df, departments=None):
    """Perform basic DataFrame analysis."""

    if df is None:
        print("No DataFrame available.")
        return

    print("\n========== DATAFRAME ANALYSIS ==========")

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nStatistical Summary:")
    print(df.describe(include="all"))

    if departments is not None:
        print("\nDepartment Information:")
        print(departments.head())

    print("\n========================================")


# 3. Filtering analysis
def filtering_analysis(students, sales):
    """Perform filtering operations."""

    print("\n========== FILTERING ANALYSIS ==========")

    print("\nStudents scoring above 80 average:")
    print(students[students["average"] > 80])

    print("\nStudents with attendance above 75%:")
    print(students[students["attendance_pct"] > 75])

    print("\nSales with quantity greater than 1:")
    print(sales[sales["quantity"] > 1])

    print("\nSales with unit price above 500:")
    print(sales[sales["unit_price"] > 500])


# 4. Sorting analysis
def sorting_analysis(students, n=5):
    """Display top and bottom students."""

    print("\n========== SORTING ANALYSIS ==========")

    print("\nTop", n, "Students:")
    print(
        students.sort_values(
            by="average",
            ascending=False
        ).head(n)
    )

    print("\nBottom", n, "Students:")
    print(
        students.sort_values(
            by="average",
            ascending=True
        ).head(n)
    )


# 5. Grouping analysis
def grouping_analysis(students, sales):
    """Perform grouping operations."""

    print("\n========== GROUPING ANALYSIS ==========")

    print("\nDepartment-wise Student Count:")
    print(
        students.groupby("department").size()
    )

    print("\nDepartment-wise Average Marks:")
    print(
        students.groupby("department")["average"].mean()
    )

    print("\nRegion-wise Sales:")
    print(
        sales.groupby("region")["quantity"].sum()
    )

    print("\nCategory-wise Revenue:")

    print(
        sales.groupby("category")["revenue"].sum()
    )


# 6. Frequency analysis
def frequency_analysis(students, sales):
    """Display frequency distributions."""

    print("\n========== FREQUENCY ANALYSIS ==========")

    print("\nGender Frequency:")
    print(students["gender"].value_counts())

    print("\nCity Frequency:")
    print(students["city"].value_counts())

    print("\nDepartment Frequency:")
    print(students["department"].value_counts())

    print("\nSales Category Frequency:")
    print(sales["category"].value_counts())

    print("\nSales Region Frequency:")
    print(sales["region"].value_counts())


# 7. Prepare sales data
def prepare_sales(sales):
    """Calculate sales revenue."""

    sales = sales.copy()

    sales["quantity"] = pd.to_numeric(
        sales["quantity"], errors="coerce"
    )

    sales["unit_price"] = pd.to_numeric(
        sales["unit_price"], errors="coerce"
    )

    sales["revenue"] = (
        sales["quantity"] * sales["unit_price"]
    )

    sales["order_date"] = pd.to_datetime(
        sales["order_date"], errors="coerce"
    )

    return sales
