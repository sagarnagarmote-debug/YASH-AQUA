
import streamlit as st
if "cart" not in st.session_state:
    st.session_state.cart = {}

def add_to_cart(product_name, price, quantity):
    if product_name in st.session_state.cart:
        st.session_state.cart[product_name]["quantity"] += quantity
    else:
        st.session_state.cart[product_name] = {
            "price": price,
            "quantity": quantity
        }
import requests
import time
SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxqchV_TGbB_Ww4FnoB4fy88WkUx8s2JsFROs3ChWDg_8zvrF2176nXv2DDBhpNWzkKnA/exec"
SECRET_TOKEN = "mozariArviCHeaken#489salgaonkar*&+-64@@##owNFgekinngDDLJ56#&";
st.set_page_config(page_title="GOVIND ENTERPRISES", page_icon="💧")
if "ge_access_done" not in st.session_state:
    st.session_state.ge_access_done = False

if not st.session_state.ge_access_done:
    st.title("GE Access")
    st.caption("Welcome to Govind Enterprises")

    login_type = st.radio(
        "Choose Account",
        ["Login", "Sign Up"],
        horizontal=True
    )

    mobile = st.text_input(
        "Mobile Number",
        max_chars=10
    )

    if st.button("Continue"):
        if len(mobile) == 10 and mobile.isdigit():
            st.session_state.ge_access_done = True
            st.rerun()
        else:
            st.warning("Enter valid 10 digit mobile number")
    st.markdown(
    "[Share App on WhatsApp](https://wa.me/?text=Welcome%20to%20Govind%20Enterprises%20-%20Open%20our%20app%3A%20https%3A%2F%2Fgovind-enterprises-uxx2dtltkjttmhee33x3qk.streamlit.app%2F)"        
    
    st.stop()
st.title("💧 GOVIND ENTERPRISES")
st.subheader("Pure Water, Doorstep Delivery")

st.write("Welcome to GOVIND ENTERPRISES")
st.link_button(
    "WhatsApp Order / Contact",
    "https://wa.me/919405047707?text=Hello%20Govind%20Enterprises"
)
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
    if st.button("Add to Cart"):
        if qty_1l > 0:
            add_to_cart("1 Litre Carton", 100, qty_1l)

        if qty_500ml > 0:
            add_to_cart("500 ml Carton", 130, qty_500ml)

        if qty_normal > 0:
            add_to_cart("Normal Water Jar", 30, qty_normal)

        if qty_cold > 0:
            add_to_cart("Cold Water Jar", 50, qty_cold)

        if qty_1l + qty_500ml + qty_normal + qty_cold > 0:
            st.success("Products added to Cart!")
        else:
            st.warning("Please select quantity first.")

    customer_name = st.text_input("Enter Your Name")

    floor = st.selectbox("Select Your Floor", ["Ground Floor", "First Floor", "Second Floor"])

    total = (qty_1l * 100) + (qty_500ml * 130) + (qty_normal * 30) + (qty_cold * 50)

    st.subheader("Total Bill")
    st.write("Total Bill: ₹", total)
    mobile_no = st.text_input("Enter Mobile Number")
    st.subheader("My Shopping Cart")

cart_total = 0

for product, details in st.session_state.cart.items():
    item_total = details["price"] * details["quantity"]
    cart_total += item_total

    st.write(
        product,
        " | Quantity:", details["quantity"],
        " | Price: ₹", item_total
    )

st.write("Cart Total: ₹", cart_total)
address = st.text_input("Enter Your Address")

if st.button("Order Now"):
    if customer_name.strip() == "":
        st.warning("Please enter your name")
    elif total == 0:
        st.warning("Please select at least one product")
    else:
        try:
            order_data = {
                "token": SECRET_TOKEN,
                "customerId": "GE-" + str(int(time.time())),
                "customerName": customer_name,
                "mobileNo": mobile_no,
                "address": address,
                "orderDetails": "Water Order",
                "totalBill": total
            }

            response = requests.post(
                SCRIPT_URL,
                json=order_data,
                timeout=30
            )

            if "Saved" in response.text:
                st.success("Your order is received and saved!")
            else:
                st.error("Order save failed: " + response.text)

        except Exception as e:
            st.error("Connection error: " + str(e))
