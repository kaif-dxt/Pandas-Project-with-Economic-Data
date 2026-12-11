# Pandas Projects: Exploring Economic Data with Python

A personal learning repository documenting my journey into data analysis and manipulation using Python and Pandas, with an application to international economic data.

The project combines foundational Pandas exercises with a practical data collection project using the **World Bank Open Data API**.

## About the Project

This repository is part of my broader journey into Python programming, data analysis, and eventually economic data science.

My objective is to develop practical skills in handling datasets, extracting information, manipulating tabular data, and exploring how programming can be applied to real-world economic questions.

The repository currently consists of two main components:

- **Pandas Fundamentals:** A collection of Python scripts exploring Pandas functionalities and data manipulation techniques.
- **World Economy Dataset Generator:** A Python program that retrieves international economic indicators from the World Bank API, processes the data, and generates structured datasets.

## Projects

### 1. Pandas Learning Exercises

A collection of individual Python scripts exploring Pandas and its applications.

Files:
- `panda1.py`
- `panda2.py`
- `panda3.py`
- `panda4.py`
- `panda5.py`
- `panda6.py`
- `panda7.py`
- `panda8.py`

These scripts document my practical exploration of data manipulation and analysis using Pandas.

### 2. World Economy Dataset Generator

**Main file:** `create_world_economy_files.py`

A Python-based data collection and processing program that retrieves economic indicators from the World Bank's public API.

**Economic indicators included:**

| Indicator | World Bank Indicator Code |
|---|---|
| GDP (current US$) | `NY.GDP.MKTP.CD` |
| Exports of goods and services (current US$) | `NE.EXP.GNFS.CD` |
| Imports of goods and services (current US$) | `NE.IMP.GNFS.CD` |

**Dataset generation process:**

1. Connects to the World Bank Indicators API.
2. Retrieves economic observations covering 2015–2025.
3. Filters out World Bank regional and other aggregate entries.
4. Identifies the latest available observation for each indicator and country.
5. Merges the collected indicators into a unified dataset.
6. Selects the 100 largest economies based on available GDP observations.
7. Exports the processed dataset into CSV and JSON formats.

**Generated files:**

- `world_economy_100.csv`
- `world_economy_100.json`

Each record includes the country name, country code, GDP, exports, imports, and their respective observation years.

*Note: The latest available observation is selected independently for each indicator. Therefore, the observation years may differ between GDP, exports, and imports.*

## Technologies & Libraries

- **Python** – Core programming language.
- **Pandas** – Data manipulation and processing.
- **Requests** – HTTP requests and API communication.
- **World Bank Indicators API** – Source of international economic data.

## Getting Started

### Requirements

- Python 3
- Pandas
- Requests

### Installation

Clone the repository:

```bash
git clone git@github.com:kaif-dxt/Pandas-Project-with-Economic-Data.git
```

Navigate into the project directory:

```bash
cd Pandas-Project-with-Economic-Data
```

Install the required libraries:

```bash
pip install pandas requests
```

### Generate the Economic Dataset

Run:

```bash
python create_world_economy_files.py
```

The program will retrieve the available data and generate the CSV and JSON files in the project directory.

No API key is required for the public World Bank Indicators API endpoints used in this project.

## Data Sources

- [World Bank Open Data](https://data.worldbank.org/)
- [World Bank Indicators API Documentation](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589)

All economic observations are retrieved from the World Bank's publicly accessible data infrastructure.

## Current Status

This is an ongoing learning project.

The repository will evolve as I continue exploring Pandas, data manipulation, statistical analysis, and applications of programming to economics.

Future improvements may include more advanced data cleaning, exploratory data analysis, economic visualizations, and additional datasets.

---

**Learning by building, exploring, and analysing real-world data.**
