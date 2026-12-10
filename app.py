
import streamlit as st

st.set_page_config(page_title="YASH AQUA", page_icon="💧")

st.title("💧 YASH AQUA")
st.subheader("Pure Water, Doorstep Delivery")

st.write("Welcome to YASH AQUA")

st.divider()

st.header("Our Products")

st.write("20 Litre Water Jar")
customer_ name =
st.text_input("Enter Your Name")
st.write("Customer Name:",customer_name)

price = 40
quantity = 5
total = price * quantity
st.write("price: ₹" , price)
st.write("Total Bill: ₹",total)

if st.button("Order Now"):
  st.success("Your order is received!")


