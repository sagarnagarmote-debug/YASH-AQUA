
import streamlit as st
st.set_page_config(page_title="GOVIND ENTERPRISES", page_icon="💧")

st.title("💧 GOVIND ENTERPRISES")
st.subheader("Pure Water, Doorstep Delivery")

st.write("Welcome to GOVIND ENTERPRISES")

st.divider()

st.header("Our Products")

st.subheader("Our Products")

customer_name = st.text_input("Enter Your Name")

st.write("### Water Products")

st.write("1 Litre Bottle - 12 Bottles per Carton - ₹100")
qty_1l = st.number_input("1 Litre Carton Quantity", min_value=0, max_value=100, value=0)

st.write("500 ml Bottle - 24 Bottles per Carton - ₹130")
qty_500ml = st.number_input("500 ml Carton Quantity", min_value=0, max_value=100, value=0)

st.write("20 Litre Normal Water Jar - ₹30")
qty_normal = st.number_input("Normal Jar Quantity", min_value=0, max_value=100, value=0)

st.write("20 Litre Cold Water Jar - ₹50")
qty_cold = st.number_input("Cold Water Jar Quantity", min_value=0, max_value=100, value=0)

floor = st.selectbox(
    "Select Your Floor",
    ["Ground Floor", "First Floor", "Second Floor"]
)

total = (qty_1l * 100) + (qty_500ml * 130) + (qty_normal * 30) + (qty_cold * 50)

st.subheader("Total Bill")
st.write("Total Bill: ₹", total)

categories = ["Water", "Vegetables", "Fruits", "Grocery", "Home Appliances", "Other Products"]

st.subheader("Shop by Category")
selected_category = st.selectbox("Choose Category", categories)

st.write("You selected:", selected_category)

if st.button("Order Now"):
    if customer_name.strip() == "":
        st.warning("Please enter your name")
    elif total == 0:
        st.warning("Please select at least one product")
    else:
        st.success("Your order is received!")
        
