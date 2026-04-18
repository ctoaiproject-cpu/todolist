import streamlit as st
import pandas as pd
from database import init_db, get_tasks, add_task, bulk_update_tasks
from datetime import datetime

# Initialize the database
init_db()

st.set_page_config(page_title="Financial Task Manager", layout="wide", page_icon="💼")

# Custom CSS for a more professional look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("💼 Financial Task Manager")
st.markdown("Welcome to your professional task management dashboard. Manage audits, tax filings, and compliance tasks with ease.")

# --- Data Loading ---
if 'refresh' not in st.session_state:
    st.session_state.refresh = 0

df = get_tasks()

# --- Sidebar & Filters ---
st.sidebar.header("Navigation & Filters")
st.sidebar.info("Use the filters below to refine the metrics and export view.")

CATEGORIES = ["Audit", "Tax", "Compliance", "Payroll", "Financial Reporting", "Internal Controls", "Other"]
PRIORITIES = ["Low", "Medium", "High", "Urgent"]
STATUSES = ["Pending", "In Progress", "Completed", "On Hold"]

filter_category = st.sidebar.multiselect("Filter by Category", CATEGORIES)
filter_status = st.sidebar.multiselect("Filter by Status", STATUSES)

filtered_df = df.copy()
if filter_category:
    filtered_df = filtered_df[filtered_df['category'].isin(filter_category)]
if filter_status:
    filtered_df = filtered_df[filtered_df['status'].isin(filter_status)]

# --- Summary Metrics ---
st.subheader("📊 Performance Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Tasks", len(filtered_df))
col2.metric("Pending/In Progress", len(filtered_df[filtered_df['status'].isin(['Pending', 'In Progress'])]))
col3.metric("Completed", len(filtered_df[filtered_df['status'] == 'Completed']))
col4.metric("Categories Active", filtered_df['category'].nunique())

st.markdown("---")

# --- Add Task Form ---
with st.expander("➕ Add New Financial Task", expanded=False):
    with st.form("add_task_form", clear_on_submit=True):
        col_t1, col_t2 = st.columns([2, 1])
        title = col_t1.text_input("Task Description/Title", placeholder="e.g. Q3 Internal Audit")
        category = col_t2.selectbox("Category", CATEGORIES)
        
        col_t3, col_t4, col_t5 = st.columns(3)
        priority = col_t3.selectbox("Priority", PRIORITIES)
        status = col_t4.selectbox("Status", STATUSES, index=0)
        due_date = col_t5.date_input("Due Date", datetime.now())
        
        notes = st.text_area("Additional Notes/Details")
        
        submit_button = st.form_submit_button("Add Task")
        
        if submit_button:
            if title:
                add_task(title, category, priority, status, due_date.strftime("%Y-%m-%d"), notes)
                st.success(f"Task '{title}' added!")
                st.rerun()
            else:
                st.error("Please provide a task title.")

# --- Task Editor ---
st.subheader("📋 Task Management")
st.markdown("Edit tasks directly in the table below. Use the **Save Changes** button to store your updates.")

# We show ALL tasks in the editor to avoid data loss on save during filtering
edited_df = st.data_editor(
    df,
    column_config={
        "id": st.column_config.NumberColumn("ID", disabled=True, format="%d"),
        "title": st.column_config.TextColumn("Title", required=True, width="large"),
        "category": st.column_config.SelectboxColumn("Category", options=CATEGORIES, required=True),
        "priority": st.column_config.SelectboxColumn("Priority", options=PRIORITIES, required=True),
        "status": st.column_config.SelectboxColumn("Status", options=STATUSES, required=True),
        "due_date": st.column_config.DateColumn("Due Date", required=True),
        "notes": st.column_config.TextColumn("Notes", width="medium"),
    },
    hide_index=True,
    num_rows="dynamic",
    use_container_width=True,
    key="task_editor_main"
)

col_s1, col_s2 = st.columns([1, 5])
if col_s1.button("💾 Save Changes", type="primary"):
    bulk_update_tasks(edited_df)
    st.success("All changes saved to database!")
    st.rerun()

# --- Export Section ---
st.markdown("---")
st.subheader("📤 Report Export")
st.write("Export the currently filtered list to CSV for use in Excel or reporting.")

csv_data = filtered_df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="📥 Download Filtered Tasks as CSV",
    data=csv_data,
    file_name=f"financial_report_{datetime.now().strftime('%Y%m%d')}.csv",
    mime='text/csv',
)

# Footer
st.markdown("---")
st.caption("Financial Task Manager v1.0 | Data stored locally in SQLite")
