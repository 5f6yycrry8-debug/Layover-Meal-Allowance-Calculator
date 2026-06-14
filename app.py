import streamlit as st
from datetime import datetime, time, timedelta

# App Title and Description
st.set_page_config(page_title="Layover Meal Calculator", page_icon="✈️")
st.title("✈️ Layover Meal Allowance Calculator")
st.write("Enter your layover start and end times to calculate your total meal allowance.")

st.divider()

# Sidebar for Meal Allowance Settings
st.sidebar.header("⚙️ Meal Allowance Settings")
st.sidebar.write("Adjust the times and amounts according to your airline's policy.")

st.sidebar.subheader("🟢 Breakfast")
bf_start = st.sidebar.time_input("Breakfast Start Time", time(6, 0))
bf_end = st.sidebar.time_input("Breakfast End Time", time(8, 0))
bf_amount = st.sidebar.number_input("Breakfast Amount ($)", value=15.0, step=1.0)

st.sidebar.subheader("🔵 Lunch")
lh_start = st.sidebar.time_input("Lunch Start Time", time(12, 0))
lh_end = st.sidebar.time_input("Lunch End Time", time(14, 0))
lh_amount = st.sidebar.number_input("Lunch Amount ($)", value=25.0, step=1.0)

st.sidebar.subheader("🔴 Dinner")
dn_start = st.sidebar.time_input("Dinner Start Time", time(18, 0))
dn_end = st.sidebar.time_input("Dinner End Time", time(20, 0))
dn_amount = st.sidebar.number_input("Dinner Amount ($)", value=35.0, step=1.0)

# Main Screen for Layover Inputs
st.subheader("📅 Layover Period (Local Time)")
col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input("Start Date (Touchdown)", datetime.today())
    start_time = st.time_input("Start Time", time(12, 0))

with col2:
    end_date = st.date_input("End Date (Takeoff)", datetime.today() + timedelta(days=1))
    end_time = st.time_input("End Time", time(12, 0))

# Combine Date and Time for calculation
layover_start = datetime.combine(start_date, start_time)
layover_end = datetime.combine(end_date, end_time)

# Calculation Logic
def calculate_allowance(start, end):
    total_amount = 0
    breakdowns = []
    
    current_date = start.date()
    end_date_limit = end.date()
    
    # Loop through each day of the layover
    while current_date <= end_date_limit:
        meals = [
            {"name": "Breakfast", "start": bf_start, "end": bf_end, "amount": bf_amount},
            {"name": "Lunch", "start": lh_start, "end": lh_end, "amount": lh_amount},
            {"name": "Dinner", "start": dn_start, "end": dn_end, "amount": dn_amount}
        ]
        
        for meal in meals:
            meal_start_dt = datetime.combine(current_date, meal["start"])
            meal_end_dt = datetime.combine(current_date, meal["end"])
            
            # Check if the full meal window falls inside the layover period
            if start <= meal_start_dt and end >= meal_end_dt:
                total_amount += meal["amount"]
                breakdowns.append({
                    "Date": current_date.strftime("%d-%b-%Y"),
                    "Meal Type": meal["name"],
                    "Amount": f"${meal['amount']:.2f}"
                })
                
        current_date += timedelta(days=1)
        
    return total_amount, breakdowns

# Calculate Button
if st.button("Calculate Allowance", type="primary"):
    if layover_start >= layover_end:
        st.error("Error: Start Time cannot be later than or equal to End Time. Please check your inputs.")
    else:
        total, details = calculate_allowance(layover_start, layover_end)
        
        st.success(f"### Total Allowance: ${total:.2f}")
        
        if details:
            st.write("📋 **Detailed Breakdown:**")
            st.table(details)
        else:
            st.info("No meals match your layover time window, or the layover period is too short.")
