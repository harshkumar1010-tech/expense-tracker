import pandas as pd
import streamlit as st

st.title("Expense Tracker")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.header("Add New Expense")
description = st.text_input("Description")
amount = st.number_input("Amount", min_value=0.0)
category = st.selectbox(
    "Category", ["Food", "Transport", "Entertainment", "Other"]
)
date = st.date_input("Expense Date")

if st.button("Add Expense"):
    if description and amount > 0:
        expense = {
            "Description": description,
            "Amount": amount,
            "Category": category,
            "Date": date,
        }
        st.session_state.expenses.append(expense)
        st.success("Expense Added Successfully...")
    else:
        st.error("Enter A Valid Description...")

st.header("Display Expenses...")
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    st.dataframe(df, use_container_width=True)

    total = df["Amount"].sum()
    st.subheader(f"Total Expenses: ₹{total:,.2f}")
else:
    st.info("No expenses added yet.")