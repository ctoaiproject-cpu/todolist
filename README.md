# 💼 Financial Task Manager

A professional, easy-to-use task management application tailored for financial specialists. Track audits, tax filings, compliance tasks, and more with a clean, Excel-like interface.

## ✨ Features

- **Professional Categorization**: Predefined categories like Audit, Tax, Compliance, and Payroll.
- **Excel-like Editing**: Edit your tasks directly in a table format.
- **Financial Dashboard**: See high-level metrics of your pending and completed tasks.
- **Local & Secure**: Your data stays on your computer in a local database (`tasks.db`).
- **One-Click Export**: Export your task list to CSV for use in Excel or reporting.

## 🚀 Getting Started (Local Setup)

### 1. Prerequisites
You need **Python** installed on your computer. 
- Download it from [python.org](https://www.python.org/downloads/).
- During installation, make sure to check the box that says **"Add Python to PATH"**.

### 2. Running the App
1. Download or clone this project folder to your computer.
2. **Windows Users**: Double-click the `run.bat` file.
3. **Mac/Linux Users**: Open a terminal in the project folder and run `./run.sh`.

The app will automatically install necessary components (Streamlit and Pandas) and open in your web browser.

## 📖 How to Use

- **Adding Tasks**: Click on the "➕ Add New Financial Task" section to expand the form. Fill in the details and click "Add Task".
- **Managing Tasks**: 
  - You can edit any cell in the "Task Management" table by clicking on it.
  - To delete a row, select it and press the "Delete" key on your keyboard.
  - To add a row directly in the table, scroll to the bottom of the table and click the "+" icon.
  - **Important**: Click the **💾 Save Changes** button below the table to permanently save your edits to the database.
- **Filtering**: Use the sidebar on the left to filter the view by Category or Status. This is useful for generating specific reports.
- **Exporting**: Click the "📥 Download Filtered Tasks as CSV" button at the bottom to save your current view as an Excel-compatible file.

## 📂 Project Structure

- `app.py`: The main application interface.
- `database.py`: Handles data storage (SQLite).
- `requirements.txt`: List of necessary software components.
- `tasks.db`: Your local database file (created automatically on first run).

---
*Created for Financial Specialists who value efficiency and simplicity.*
