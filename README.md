# 🎓 Student Data Processing & Reporting System

**Developed by: Anshuman Mishra**

**Python Lab Assessment 2 | CSE601**

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Analysis-013243?logo=numpy)](https://numpy.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas)](https://pandas.pydata.org/)

---

## 📌 Project Overview

The **Student Data Processing & Reporting System** is a Python-based application developed for Lab Assessment 2 in **Problem Solving and Advanced Programming Concepts (CSE601)**.

The project demonstrates practical use of Python programming, data cleaning, data structures, NumPy, Pandas, statistical analysis, report generation, and unit testing. It processes student, sales, and department datasets and converts raw data into structured information and analytical reports.

## 🎯 Project Objectives

- Load and process CSV datasets.
- Identify and handle missing values, duplicate records, and invalid data.
- Apply Python collections and data structures.
- Perform numerical and statistical analysis using NumPy.
- Clean, filter, sort, group, and analyse data using Pandas.
- Calculate student grades and academic performance.
- Analyse sales and departmental performance.
- Generate CSV and text reports.
- Validate functionality through automated unit testing.
- Organise the application into reusable Python modules.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical and statistical analysis |
| Pandas | Data cleaning and manipulation |
| CSV | Dataset storage and exchange |
| Unittest | Automated testing |
| PyCharm | Development environment |
| Git | Version control |
| GitHub | Repository hosting |
| Markdown | Project documentation |

## 📂 Project Structure

```text
Student-Data-Processing-Reporting-System/
│
├── data/                   # Input and processed datasets
├── output/                 # Generated reports and analysis files
├── tests/                  # Test-related files
│
├── collections_ops.py      # Python collection operations
├── data_cleaning.py        # Data cleaning and validation
├── data_loader.py          # Dataset loading
├── main.py                 # Main application entry point
├── numpy_analysis.py       # NumPy-based analysis
├── pandas_analysis.py     # Pandas-based analysis
├── reports.py              # Report generation
├── test_numpy.py           # NumPy-related tests
├── requirements.txt        # Project dependencies
├── .gitignore
└── README.md
```

## 📚 Module Description

| Module | Description |
|---|---|
| `main.py` | Main application and workflow execution |
| `data_loader.py` | Loads CSV files and datasets |
| `data_cleaning.py` | Handles missing values, duplicates, and invalid records |
| `collections_ops.py` | Implements Python collection operations |
| `numpy_analysis.py` | Performs numerical and statistical calculations |
| `pandas_analysis.py` | Performs filtering, sorting, grouping, and data analysis |
| `reports.py` | Generates structured analytical reports |
| `test_numpy.py` | Contains NumPy-related tests |
| `requirements.txt` | Lists the project dependencies |

## ⚙️ Project Workflow

```text
Raw CSV Datasets
       ↓
Data Loading
       ↓
Data Cleaning and Validation
       ↓
Python Collections
       ↓
NumPy Statistical Analysis
       ↓
Pandas Data Analysis
       ↓
Automated Report Generation
       ↓
Unit Testing and Validation
```

## 🧹 Data Cleaning

The project demonstrates the following data-cleaning operations:

- Duplicate record removal
- Missing numerical value handling using median
- Missing categorical value handling
- Invalid data identification
- Data type conversion
- Data validation
- Cleaned dataset generation

### Student Data Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 20 |
| Cleaned records | 18 |
| Duplicate records | 2 |
| Invalid values identified | 1 |
| Numerical values filled | 3 |
| Text values filled | 1 |

## 📊 Student Performance Analysis

The student analysis module evaluates academic performance using statistical calculations, grade assignment, and departmental grouping.

| Performance Metric | Result |
|---|---:|
| Total students | 18 |
| Passed students | 16 |
| Failed students | 2 |
| Pass percentage | 88.89% |
| Average percentage | 74.43% |
| Highest percentage | 93.67% |
| Lowest percentage | 35.00% |

### Department-wise Performance

| Department | Students | Average Percentage |
|---|---:|---:|
| CSE | 7 | 80.48% |
| ECE | 6 | 77.44% |
| MECH | 5 | 62.33% |

### Key Findings

- CSE achieved the highest departmental average.
- 16 out of 18 students successfully passed.
- The overall average student percentage was 74.43%.
- Department-wise grouping helps identify differences in academic performance.

## 💰 Sales Data Analysis

The sales analysis module processes transaction records and generates product-wise, region-wise, and monthly sales insights.

| Sales Metric | Result |
|---|---:|
| Original records | 20 |
| Cleaned records | 18 |
| Total sales | ₹8,08,100 |
| Average sales | ₹44,894.44 |
| Highest revenue product | Laptop |
| Laptop revenue | ₹4,31,000 |
| Lowest revenue product | Pen |
| Pen revenue | ₹1,000 |
| Highest revenue region | West |
| West region revenue | ₹2,35,000 |

### Monthly Sales Summary

| Month | Total Sales |
|---|---:|
| January | ₹37,500 |
| February | ₹87,000 |
| March | ₹3,43,800 |
| April | ₹3,39,800 |
| **Total** | **₹8,08,100** |

## 📈 NumPy Implementation

NumPy is used for numerical and statistical operations, including:

- Array-based calculations
- Mean and median
- Minimum and maximum values
- Numerical data processing
- Statistical performance analysis

## 🐼 Pandas Implementation

Pandas is used for structured data processing and analysis, including:

- DataFrame creation
- CSV file processing
- Missing-value handling
- Duplicate removal
- Data filtering and sorting
- Grouping and aggregation
- Frequency analysis
- Grade assignment
- Sales data preparation
- CSV report generation

## 📑 Generated Reports

Generated reports and analysis files are stored in the `output/` directory.

| Report | Description |
|---|---|
| `student_report.txt` | Student academic performance summary |
| `sales_report.txt` | Sales performance summary |
| `data_quality_report.txt` | Data cleaning and quality statistics |
| `student_analysis.csv` | Processed student analysis |
| `sales_analysis.csv` | Processed sales analysis |

The reports provide structured results for reviewing the processed datasets and their analysis.

## 🚀 Installation and Execution

### 1. Prerequisites

Install the following:

- Python 3
- Git
- PyCharm or another Python IDE

### 2. Clone this repository

```bash
git clone https://github.com/anshumanmishra1/Student-Data-Processing-Reporting-System.git
```

### 3. Open the project directory

```bash
cd Student-Data-Processing-Reporting-System
```

### 4. Create a virtual environment

```bash
python -m venv .venv
```

### 5. Activate the virtual environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
source .venv/bin/activate
```

### 6. Install dependencies

```bash
pip install -r requirements.txt
```

The project uses NumPy and Pandas for data processing and analysis. Installing from `requirements.txt` is recommended so that the environment matches the project dependency list.

### 7. Run the application

```bash
python main.py
```

Follow the options provided by the application to run the available processing operations.

### 8. View generated reports

After running the application, check the `output/` directory for generated CSV and text reports.

## 🧪 Automated Unit Testing

The project includes test-related files and uses Python's `unittest` framework.

Run test discovery from the project root:

```bash
python -m unittest discover -v
```

The project README records the following test results:

| Metric | Result |
|---|---:|
| Implemented tests | 20 |
| Passed tests | 20 |
| Failed tests | 0 |
| Errors | 0 |
| Test pass rate | 100% |

```text
Ran 20 tests

OK
```

These figures are the reported results for the project's recorded test run. Test outcomes may vary if the code or test data is changed.

## ✨ Key Features

- Modular Python architecture
- Automated data cleaning
- Missing-value handling
- Duplicate detection
- Statistical analysis
- Student grade calculation
- Department-wise performance analysis
- Product-wise sales analysis
- Region-wise sales analysis
- Monthly sales analysis
- Automated report generation
- CSV and text exports
- Automated unit testing
- Git and GitHub version control
- Reusable Python modules

## 🔮 Future Enhancements

- Interactive dashboards using Power BI
- Data visualisation using Matplotlib
- Database integration using MySQL
- Graphical user interface
- More extensive exception handling
- Additional automated test coverage
- Predictive analysis using machine learning

## 🎓 Academic Information

| Field | Details |
|---|---|
| Developer | Anshuman Mishra |
| Subject | Problem Solving and Advanced Programming Concepts |
| Subject Code | CSE601 |
| Assessment | Lab Assessment 2 |
| Project | Student Data Processing & Reporting System |
| Specialization | Artificial Intelligence and Machine Learning |

## 📝 Conclusion

The Student Data Processing & Reporting System demonstrates the practical application of Python programming and data analytics concepts. It brings together data loading, data cleaning, Python collections, NumPy, Pandas, report generation, and testing in a modular project.

The generated reports turn raw datasets into structured information and demonstrate the importance of data quality, statistical analysis, and organised programming.

## 👨‍💻 About the Developer

**Anshuman Mishra**

Interested in Python programming, data analytics, artificial intelligence, machine learning, and software development.

**GitHub:** [@anshumanmishra1](https://github.com/anshumanmishra1)

## 🔗 Repository

[Student Data Processing & Reporting System](https://github.com/anshumanmishra1/Student-Data-Processing-Reporting-System)

## 📢 Academic Disclaimer

This project was developed for academic learning and laboratory assessment purposes.

---

**Designed and Developed by Anshuman Mishra**

**Python • NumPy • Pandas • Data Analytics • Automated Testing**

⭐ **Project Status: Completed**