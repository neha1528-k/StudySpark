
# StudySpark

## Study Habit Analyzer & Exam Readiness Planner

StudySpark is a Python-based application that helps students
understand their study habits and prepare for examinations.

## Features

- Study session tracking
- Study hours analysis
- Focus level analysis
- Cramming index calculation
- Exam readiness scores
- Interactive visualizations
- Study records and marks analysis

## Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Requests
- Pytest

## Project Structure

- data/raw: Original CSV datasets
- data/processed: Cleaned datasets
- src: Python modules
- tests: Automated tests
- app.py: Main dashboard

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the dashboard:

```bash
python -m streamlit run app.py
```

Run tests:

```bash
python -m pytest tests -v
```
