
import streamlit as st
import request
st.set_page_config(page_title="GOVIND ENTERPRISES", page_icon="💧")

st.title("💧 GOVIND ENTERPRISES")
st.subheader("Pure Water, Doorstep Delivery")

st.write("Welcome to GOVIND ENTERPRISES")

st.divider()

st.header("Our Products")

st.subheader("Our Products")

st.subheader("Shop by Category")

categories = ["Water", "Vegetables", "Fruits", "Grocery", "Home Appliances", "Other Products"]

selected_category = st.selectbox("Choose Category", categories)

if selected_category == "Water":

    st.write("### Water Products")

    st.write("1 Litre Bottle - 12 Bottles per Carton - ₹100")
    qty_1l = st.number_input("1 Litre Carton Quantity", min_value=0, max_value=100, value=0)

    st.write("500 ml Bottle - 24 Bottles per Carton - ₹130")
    qty_500ml = st.number_input("500 ml Carton Quantity", min_value=0, max_value=100, value=0)

    st.write("20 Litre Normal Water Jar - ₹30")
    qty_normal = st.number_input("Normal Jar Quantity", min_value=0, max_value=100, value=0)

    st.write("20 Litre Cold Water Jar - ₹50")
    qty_cold = st.number_input("Cold Jar Quantity", min_value=0, max_value=100, value=0)

    customer_name = st.text_input("Enter Your Name")

    floor = st.selectbox("Select Your Floor", ["Ground Floor", "First Floor", "Second Floor"])

    total = (qty_1l * 100) + (qty_500ml * 130) + (qty_normal * 30) + (qty_cold * 50)

    st.subheader("Total Bill")
    st.write("Total Bill: ₹", total)
    [20/12, 5:14 pm] GE: mobile_no = st.text_input("Enter Mobile Number")
    address =st.text_input("Enter Your Address")
    
    st.warning("Please enter your name")
        elif total == 0:
    st.warning("Please select at least one product")
        else:
    st.success("Your order is received!")
[20/12, 5:15 pm] +91 98608 77707: mobile_no = st.text_input("Enter Mobile Number")
address = st.text_input("Enter Your Address")

if st.button("Order Now"):
    if customer_name.strip() == "":
        st.warning("Please enter your name")
    elif total == 0:
        st.warning("Please select at least one product")
    else:
        st.success("Your order is received!")
