
import streamlit as st
from urllib.parse import quote

st.set_page_config(
    page_title="Ajay General Store",
    page_icon="🛒",
    layout="wide"
)

st.markdown("""
<style>
.stApp {background-color:#f5f9f4;}
h1 {color:#167443;}
.product {
    background:white;
    padding:15px;
    border-radius:12px;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.title("🛒 AJAY GENERAL STORE")
st.subheader("Your Everyday Shopping Partner")
st.write("Welcome! Shop your daily essentials here.")
st.divider()

products = [
    {"name":"Rice","price":60,"emoji":"🍚","category":"Grains"},
    {"name":"Wheat Flour","price":40,"emoji":"🌾","category":"Grains"},
    {"name":"Sugar","price":45,"emoji":"🧂","category":"Grains"},
    {"name":"Milk","price":30,"emoji":"🥛","category":"Dairy"},
    {"name":"Butter","price":55,"emoji":"🧈","category":"Dairy"},
    {"name":"Tea","price":120,"emoji":"🍵","category":"Beverages"},
    {"name":"Cooking Oil","price":150,"emoji":"🫗","category":"Essentials"},
    {"name":"Biscuits","price":20,"emoji":"🍪","category":"Snacks"},
    {"name":"Noodles","price":15,"emoji":"🍜","category":"Snacks"}
]

if "cart" not in st.session_state:
    st.session_state.cart = {}

page = st.sidebar.radio(
    "Menu",
    ["Home", "Shop Products", "My Cart", "Contact Us"]
)

if page == "Home":
    st.header("Welcome to Our Store! 🛍️")
    st.write("Everything you need, all in one place.")
    st.success("Quality products at convenient prices.")
    a,b,c = st.columns(3)
    a.metric("Products",len(products))
    b.metric("Categories",len(set(p["category"] for p in products)))
    c.metric("Store","Online")
    st.subheader("Why Shop With Us?")
    st.write("✅ Daily grocery essentials")
    st.write("✅ Easy online shopping")
    st.write("✅ Convenient ordering")

elif page == "Shop Products":
    st.header("🛍️ Our Products")
    search = st.text_input("Search products")
    categories = ["All"] + sorted(set(p["category"] for p in products))
    category = st.selectbox("Choose Category",categories)

    filtered = [
        p for p in products
        if search.lower() in p["name"].lower()
        and (category == "All" or p["category"] == category)
    ]

    cols = st.columns(2)
    for i,p in enumerate(filtered):
        with cols[i % 2]:
            st.markdown(
                f"### {p['emoji']} {p['name']}"
            )
            st.write(f"Category: {p['category']}")
            st.write(f"Price: ₹{p['price']}")
            if st.button("Add to Cart",key=p["name"]):
                name = p["name"]
                st.session_state.cart[name] = (
                    st.session_state.cart.get(name,0)+1
                )
                st.success("Added to cart!")

elif page == "My Cart":
    st.header("🛒 My Shopping Cart")
    total = 0

    if not st.session_state.cart:
        st.info("Your cart is empty.")
    else:
        for name,qty in st.session_state.cart.items():
            product = next(p for p in products if p["name"] == name)
            amount = product["price"] * qty
            total += amount
            st.write(f"{name} x {qty} = ₹{amount}")

        st.subheader(f"Total: ₹{total}")
        if st.button("Clear Cart"):
            st.session_state.cart = {}
            st.rerun()

        phone = "91XXXXXXXXXX"
        message = "Hello Ajay General Store! My order:\\n"
        for name,qty in st.session_state.cart.items():
            message += f"{name} x {qty}\\n"
        message += f"Total: Rs. {total}"

        st.link_button(
            "Order on WhatsApp 💬",
            "https://wa.me/" + phone + "?text=" + quote(message)
        )
        st.caption("Replace XXXXXXXXXX with your shop WhatsApp number.")

elif page == "Contact Us":
    st.header("📞 Contact Us")
    st.write("Ajay General Store")
    st.write("Address: Add your shop address")
    st.write("Phone: Add your contact number")
    st.write("Opening Hours: Add shop timings")
    st.success("Thank you for visiting!")
