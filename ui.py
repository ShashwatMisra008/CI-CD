import streamlit as st
from app import calculate_bill, calculate_final_price, check_customer

st.set_page_config(page_title="Billing & Senior Discount Calculator", page_icon="🧾", layout="centered")

st.title("Billing & Senior Discount Calculator")
st.write("Enter customer and purchase details below to calculate the bill, eligibility, and final price.")

col1, col2, col3 = st.columns(3)

with col1:
    price = st.number_input("Unit Price (₹)", min_value=0.0, value=100.0, step=10.0)

with col2:
    quantity = st.number_input("Quantity", min_value=0, value=2, step=1)

with col3:
    age = st.number_input("Customer Age", min_value=0, max_value=120, value=65, step=1)

st.divider()

if st.button("Calculate", type="primary", use_container_width=True):
    try:
        eligibility = check_customer(int(age))
        total_bill = calculate_bill(float(price), int(quantity))
        final_price = calculate_final_price(total_bill, int(age))
        discount_applied = total_bill - final_price

        res1, res2, res3 = st.columns(3)
        res1.metric("Customer Status", eligibility)
        res2.metric("Total Bill", f"₹{total_bill:,.2f}")
        res3.metric("Final Payable", f"₹{final_price:,.2f}", delta=f"-₹{discount_applied:,.2f}" if discount_applied > 0 else "No discount")

        if eligibility == "Not Eligible":
            st.warning("Customer is under 18 (Not Eligible).")
        elif age > 60:
            st.success("20% senior citizen discount applied (age > 60).")
        else:
            st.info("Regular pricing applied (age 60 or below).")

    except ValueError as err:
        st.error(f"Invalid input: {err}")