
import streamlit as st
st.set_page_config(page_title="GOVIND ENTERPRISES", page_icon="💧")

st.title("💧 Govind ENTERPRISES")
st.subheader("Online Shopping - Water . Vegetables . Frits . Grocery")

st.write("Welcome to YASH AQUA")

st.divider()

st.header("Our Products")

st.write("20 Litre Water Jar")
customer_name = st.text_input("Enter Your Name")

st.write("Customer Name:",customer_name)

price = 40
quantity = st.number_input("Select Jar Quantity", min_value=1, max_value=20, value=1)
floor = st.selectbox("Select Your Floor", ["Ground Floor", "First Floor", "Second Floor"])
if floor == "Ground Floor":
  price = 40

elif floor == "First Floor":
  price = 50

elif floor == "Second Floor":
  price = 60
total = price * quantity
st.write("price: ₹" , price)
st.write("Total Bill: ₹",total)

if st.button("Order Now"):
  st.success("Your order is received!")
  st.write("Select Your Category")
  categories = ["Water", "Vegetables", "Fruits", "Grocery", "Home Appliances", "Other Products"]
  selected_category = st.selectbox("Choose Category", categories)
  st.write("You selected:", selected_category)


