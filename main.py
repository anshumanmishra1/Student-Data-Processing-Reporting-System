from data_cleaning import clean_data
from pathlib import Path

from data_loader import load_csv, load_from_records
from data_cleaning import clean_data
from collections_ops import collections_analysis
from numpy_analysis import numpy_analysis

from pandas_analysis import (
    assign_grades,
    dataframe_analysis,
    filtering_analysis,
    sorting_analysis,
    grouping_analysis,
    frequency_analysis,
    prepare_sales
)

from reports import (
    student_report,
    sales_report,
    data_quality_report
)

def main():

    base = Path(__file__).resolve().parent
    data = base / "data"
    output = base / "output"

    output.mkdir(exist_ok=True)

    print("STEP 1: LOADING DATA")

    students = load_csv(
        data / "students.csv",
        [
            "student_id", "name", "department", "gender",
            "maths", "science", "english",
            "attendance_pct", "city"
        ]
    )

    sales = load_csv(
        data / "sales.csv",
        [
            "order_id", "product", "category", "region",
            "quantity", "unit_price", "order_date"
        ]
    )

    departments = load_csv(
        data / "departments.csv",
        ["department", "HOD", "building"]
    )

    if any(df is None for df in [students, sales, departments]):
        print("Unable to load CSV files.")
        return

    # STEP 2: DATA CLEANING

    print("\nSTEP 2: DATA CLEANING")

    students, student_summary = clean_data(
        students,
        id_column="student_id",
        numeric_columns=[
            "maths", "science", "english", "attendance_pct"
        ],
        text_columns=[
            "name", "department", "gender", "city"
        ]
    )

    sales, sales_summary = clean_data(
        sales,
        id_column="order_id",
        numeric_columns=[
            "quantity", "unit_price"
        ],
        text_columns=[
            "product", "category", "region"
        ]
    )

    print("\nStudent data cleaned successfully.")
    print(students.head())

    print("\nSales data cleaned successfully.")
    print(sales.head())


if __name__ == "__main__":
    main()


