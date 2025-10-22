# 🚗 Automobile Sales Recession Impact Analysis

A comprehensive data analysis and visualization project examining how recessions impact automobile sales across different vehicle types using historical data from 1980-2023.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Project Structure](#project-structure)
- [Dashboard Navigation](#dashboard-navigation)
- [Analysis Components](#analysis-components)
- [Key Findings](#key-findings)
- [Technologies Used](#technologies-used)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## 📊 Project Overview

**XYZAutomotives** is a vehicle manufacturing company seeking to understand how recessions impact automobile sales. This project analyzes historical automobile sales data from 1980 to 2023, focusing on six major recession periods:

1. **1980** - First recession period
2. **1981-1982** - Second recession period
3. **1991** - Third recession period
4. **2000-2001** - Dot-com bubble burst
5. **2007-2009** - Financial crisis
6. **2020** - COVID-19 pandemic

### Recession Periods Impact:

The analysis reveals that sales decline by approximately **25-30%** during recession periods compared to non-recession times.

---

## ✨ Features

### 📈 Interactive Dashboard

- **7 different analysis sections** with interactive visualizations
- **Real-time filtering** and data exploration
- **Multiple visualization types**: Line charts, bar charts, scatter plots, pie charts, heatmaps

### 📊 Data Analysis

- **Sales trend analysis** across years and vehicle types
- **Economic indicator correlations** (GDP, unemployment, consumer confidence)
- **Seasonality impact** on sales patterns
- **Advertising expenditure** analysis

### 🔄 Automated Pipeline

- **3-stage data processing pipeline**:
  - Stage 1: Data validation and preprocessing
  - Stage 2: Statistical analysis
  - Stage 3: Report generation
- **Automated report generation** in multiple formats (TXT, CSV)
- **Progress tracking** for pipeline execution

### 📥 Export Capabilities

- Download analysis reports (TXT format)
- Export summary statistics (CSV format)
- Download vehicle analysis
- Export correlation matrices

---

## 🔧 Prerequisites

Before running this project, ensure you have:

- **Python 3.8 or higher** - [Download](https://www.python.org/downloads/)
- **pip** (Python package manager) - Usually comes with Python
- **Git** (optional) - For cloning the repository
- **4GB RAM** minimum
- **Internet connection** - For loading data from cloud source

### System Requirements

- **OS**: Windows, macOS, or Linux
- **Storage**: ~500MB for dependencies and data
- **Display**: 1280x720 or higher resolution

---

## 💻 Installation

### Step 1: Clone or Download the Project

**Option A: Using Git**

```bash
git clone https://github.com/yourusername/automobile-sales-analysis.git
cd automobile-sales-analysis
```

**Option B: Manual Download**
Download the project folder and extract it to your desired location.

### Step 2: Navigate to Project Directory

```powershell
cd "c:\Users\LENOVO X1 CARBON\Desktop\Analyzing-the-Impact-of-Recession-on-Automobile-Sales"
```

### Step 3: Install Dependencies

**Recommended: Using the provided installation script**

```powershell
# On Windows PowerShell
python -m pip install --upgrade pip
python -m pip install streamlit pandas numpy matplotlib seaborn plotly openpyxl
```

**Or install packages individually:**

```powershell
pip install streamlit
pip install pandas
pip install numpy
pip install matplotlib
pip install seaborn
pip install plotly
pip install openpyxl
```

### Step 4: Verify Installation

```powershell
python -c "import streamlit, pandas, numpy, matplotlib, seaborn, plotly; print('✓ All packages installed successfully!')"
```

---

## 🚀 How to Run

### Method 1: Using PowerShell Script (Recommended for Windows)

```powershell
# Navigate to project directory
cd "c:\Users\LENOVO X1 CARBON\Desktop\Analyzing-the-Impact-of-Recession-on-Automobile-Sales"

# Run the dashboard
.\run_dashboard.ps1
```

### Method 2: Direct Command Line

**Windows PowerShell:**

```powershell
python -m streamlit run dashboard.py
```

**Command Prompt (cmd):**

```cmd
streamlit run dashboard.py
```

**macOS/Linux:**

```bash
streamlit run dashboard.py
```

### Method 3: Alternative Port (If Port 8501 is Busy)

```powershell
streamlit run dashboard.py --server.port 8502
```

### Step: Access the Dashboard

After running the command, the dashboard will automatically open in your browser at:

```
http://localhost:8501
```

If it doesn't open automatically, manually visit the URL above.

---

## 📁 Project Structure

```
Analyzing-the-Impact-of-Recession-on-Automobile-Sales/
│
├── dashboard.py                 # Main Streamlit dashboard application
├── pipeline.py                  # Data processing pipeline (standalone)
├── run_dashboard.ps1            # PowerShell script to run dashboard
├── run_dashboard.bat            # Batch script for Windows
│
├── README.md                    # This file
├── requirements.txt             # Python dependencies
│
└── reports/                     # Generated reports directory (created after pipeline execution)
    ├── analysis_report_*.txt
    ├── summary_statistics_*.csv
    ├── vehicle_analysis_*.csv
    └── correlation_matrix_*.csv
```

---

## 🎯 Dashboard Navigation

### Home Pages

#### 1. **Problem Statement**

- Background on XYZAutomotives challenges
- Key business questions
- Analysis objectives
- Recession periods overview

#### 2. **Data Overview**

- Dataset statistics and summary
- Total records, time period, recession vs non-recession breakdown
- Vehicle type distribution
- Dataset preview and detailed statistics

#### 3. **Sales Trends** (Task 1.1)

- Annual sales fluctuations
- Recession period annotations
- Key observations and insights
- Interactive line chart with hover details

#### 4. **Vehicle Type Analysis** (Tasks 1.2 & 1.3)

- Sales trends by vehicle type during recessions
- Vehicle-wise comparisons
- Overall recession vs non-recession impact
- Grouped bar charts and insights

#### 5. **Economic Indicators** (Tasks 1.4 & 1.9)

- GDP variations during recession and non-recession periods
- Unemployment rate impact on sales
- Economic correlation with automobile sales
- Side-by-side comparisons

#### 6. **Seasonality & Expenditure** (Tasks 1.5, 1.7, 1.8)

- Seasonality impact bubble chart
- Monthly sales patterns
- Advertising expenditure analysis
- Vehicle type expenditure breakdown

#### 7. **Correlations & Insights** (Task 1.6)

- Consumer confidence vs sales
- Vehicle price vs sales correlation
- Correlation matrix heatmap
- Key findings summary

#### 8. **Pipeline Execution**

- Run complete analysis pipeline
- 3-stage execution with progress tracking
- Generate automated reports
- Download results

---

## 📊 Analysis Components

### Task 1.1: Annual Sales Fluctuations

Visualizes how automobile sales fluctuate year by year with clear indicators of recession periods.

### Task 1.2: Vehicle Type Sales Trends

Analyzes sales trends for different vehicle types during recession periods, showing which types are most resilient.

### Task 1.3: Vehicle-Wise Sales Comparison

Compares sales performance of different vehicle types between recession and non-recession periods.

### Task 1.4: GDP Variations

Examines GDP trends during recession vs non-recession periods and correlation with sales.

### Task 1.5: Seasonality Impact

Bubble chart showing how seasonality and seasonal weights affect automobile sales throughout the year.

### Task 1.6: Correlation Analysis

Scatter plots and heatmap showing relationships between:

- Consumer confidence and sales
- Vehicle price and sales
- Other economic indicators and sales

### Task 1.7: Advertising Expenditure

Pie charts showing advertising spend distribution between recession and non-recession periods.

### Task 1.8: Vehicle Type Expenditure

Breakdown of advertising expenditure by vehicle type during recession periods.

### Task 1.9: Unemployment Rate Impact

Analysis of how unemployment rates affect sales across different vehicle types.

---

## 🔍 Key Findings

### Sales Impact

- **~25-30% decline** in average automobile sales during recession periods
- Non-recession average: ~600-650 units
- Recession average: ~450-500 units

### Vehicle Type Insights

- **Most Affected**: Executive cars and Sports vehicles (luxury segment)
- **Most Resilient**: Small family cars and Supermini cars (economy segment)
- **Moderate Impact**: Medium family cars

### Economic Correlations

- **Strong Negative**: Unemployment rate → Sales decline
- **Moderate Positive**: Consumer confidence → Sales increase
- **Moderate Negative**: GDP reduction → Sales decline

### Seasonality

- **Peak Month**: April shows highest sales
- **Moderate Impact**: Seasonal variations are less impactful than economic cycles
- **Consistent Pattern**: Similar seasonal trends across recession and non-recession periods

### Advertising Strategy

- **More Spending**: Non-recession periods receive higher advertising investment
- **Strategic Focus**: During recessions, advertising shifts toward affordable vehicle types
- **ROI Consideration**: Budget allocation optimized based on market conditions

---

## 🛠 Technologies Used

### Backend

- **Python 3.8+** - Programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Scikit-learn** - Statistical analysis

### Visualization

- **Streamlit** - Web application framework
- **Plotly** - Interactive visualizations
- **Matplotlib** - Static plots
- **Seaborn** - Statistical visualizations

### Data Source

- **Cloud CSV**: Historical Automobile Sales Dataset (AWS S3)
- **Format**: CSV with 13 variables
- **Time Period**: 1980-2023
- **Records**: 1,000+ observations

### Environment

- **IDE**: VS Code, PyCharm, or any Python IDE
- **Version Control**: Git
- **Package Manager**: pip

---

## 🐛 Troubleshooting

### Issue 1: Streamlit Command Not Found

**Error:**

```
streamlit: The term 'streamlit' is not recognized
```

**Solution:**

```powershell
# Reinstall streamlit
python -m pip install --force-reinstall streamlit

# Or use Python module path
python -m streamlit run dashboard.py
```

### Issue 2: Port 8501 Already in Use

**Error:**

```
Port 8501 is already in use
```

**Solution:**

```powershell
# Use a different port
streamlit run dashboard.py --server.port 8502

# Or kill the process using port 8501
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

### Issue 3: Data Failed to Load

**Error:**

```
Failed to load data from URL
```

**Solution:**

- Check your internet connection
- Verify the data URL is accessible
- The data loads from: `https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/...`

### Issue 4: Plots Not Displaying

**Error:**

```
Visualizations not showing
```

**Solution:**

- Clear browser cache (Ctrl+Shift+Delete)
- Try in incognito/private mode
- Update browser to latest version
- Try a different browser

### Issue 5: Python Not Found

**Error:**

```
'python' is not recognized
```

**Solution:**

- Install Python from [python.org](https://www.python.org/downloads/)
- Add Python to PATH during installation
- Restart your terminal after installation
- Use `python3` instead of `python` on macOS/Linux

### Issue 6: Memory/Performance Issues

**Solution:**

- Close other applications
- Increase system RAM allocation
- Filter data before loading large analyses
- Use lighter browser for Streamlit

### Issue 7: KeyError - Column Not Found

**Error:**

```
KeyError: "['Unemployment_Rate'] not in index"
```

**Solution:**

1. This error occurs when a column name in the dataset doesn't match expected names
2. The dashboard now includes a "Dataset Columns" section in Data Overview
3. Check the actual column names in your dataset
4. The application automatically filters to available columns
5. Ensure data is loaded correctly from the cloud source

**To diagnose:**

- Go to "Data Overview" page
- Expand "View all columns" section
- Verify column names match your expectations

---

## 📋 Data Dictionary

### Dataset Variables

| Variable                | Type     | Description                    |
| ----------------------- | -------- | ------------------------------ |
| Date                    | DateTime | Date of observation            |
| Recession               | Binary   | 1=Recession, 0=Normal          |
| Automobile_Sales        | Integer  | Number of vehicles sold        |
| GDP                     | Float    | Per capita GDP in USD          |
| Unemployment_Rate       | Float    | Monthly unemployment rate (%)  |
| Consumer_Confidence     | Float    | Consumer confidence index      |
| Seasonality_Weight      | Float    | Seasonality effect weight      |
| Price                   | Float    | Average vehicle price          |
| Advertising_Expenditure | Float    | Advertising spending           |
| Vehicle_Type            | String   | Type of vehicle (5 categories) |
| Competition             | Float    | Market competition measure     |
| Month                   | Integer  | Month (1-12)                   |
| Year                    | Integer  | Year (1980-2023)               |

---

## 📈 Expected Output Examples

### Dashboard Sections

- 7 interactive tabs with different analyses
- 15+ interactive visualizations
- Real-time statistics and metrics
- Downloadable reports and data

### Pipeline Output

```
STAGE 1: DATA PROCESSING
✓ Data loaded: 10,000 records, 13 columns
✓ Data validation passed
✓ Preprocessing completed

STAGE 2: STATISTICAL ANALYSIS
✓ Overall statistics calculated
✓ Vehicle type analysis completed
✓ Economic indicators analyzed
✓ Correlation analysis completed

STAGE 3: REPORT GENERATION
✓ Text report saved: analysis_report_20240115_143025.txt
✓ Statistics saved: summary_statistics_20240115_143025.csv
✓ Vehicle analysis saved: vehicle_analysis_20240115_143025.csv
✓ Correlation report saved: correlation_matrix_20240115_143025.csv

✅ PIPELINE EXECUTION SUCCESSFUL
```

## 👥 Authors

- **Data Analysis Team** - XYZAutomotives
- **Dashboard Development** - Data Engineering Team
- **Project Supervisor** - [Dr. Pooja]

---

## 📞 Support & Contact

- **Issues**: Report issues via GitHub Issues
- **Questions**: Contact the development team
- **Email**: support@xyzautomotives.com
- **Documentation**: See inline code comments

---

## 🎓 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Plotly Documentation](https://plotly.com/python/)
- [Python Data Analysis](https://www.datacamp.com/)

---

## ✅ Quick Checklist

- [ ] Python 3.8+ installed
- [ ] All dependencies installed
- [ ] Internet connection available
- [ ] Port 8501 available or alternate port specified
- [ ] Run `run_dashboard.ps1` or `streamlit run dashboard.py`
- [ ] Dashboard opens at http://localhost:8501

---

## 🚀 Getting Started (Quick Start)

```powershell
# 1. Navigate to project directory
cd "c:\Users\LENOVO X1 CARBON\Desktop\Analyzing-the-Impact-of-Recession-on-Automobile-Sales"

# 2. Install dependencies (if not done)
python -m pip install streamlit pandas numpy matplotlib seaborn plotly

# 3. Run dashboard
python -m streamlit run dashboard.py

# 4. Open browser to http://localhost:8501
# Done! 🎉
```

---

## 📅 Version History

- **v1.0** (January 2024) - Initial release with 9 analysis tasks, interactive dashboard, and automated pipeline

---

## ⚠️ Important Notes

- Data is loaded from a cloud source. Ensure you have internet connectivity.
- First-time data loading may take 10-15 seconds.
- Reports are generated in the `reports/` directory with timestamps.
- Pipeline execution can take 2-5 minutes depending on system performance.
- All analysis is based on historical data from 1980-2023.

---

**Last Updated**: January 2024
**Status**: ✅ Production Ready
**Support Level**: Active Development

---

For more information, detailed analysis methods, or advanced usage, please refer to the individual task documentation within the dashboard.

Happy Analyzing! 🎉📊
# Analyzing-the-Impact-of-Recession-on-Automobile-Sales
