import streamlit as st
st.markdown(
    """<style>
    .stApp {
        background-image: url(https://img.freepik.com/premium-photo/jewelry-shop-business-template_1257223-46773.jpg);
        background-size: cover;
        background-color:peachpuff;
        font-family: 'Georgia', serif;
        text-color: gold;
        text-align: center;
        }
        <style>
        """, unsafe_allow_html=True
)
st.set_page_config(page_title="Jewellery Store", layout="centered")
st.header(":rainbow[👑Welcome to the Jwellery Store 👑]")


# ---------------- SESSION STATE ---------------- #
if "cart" not in st.session_state: 
    st.session_state.cart = []

# ---------------- LAYOUT ---------------- #
col1, col2 = st.columns(2)
# ---------------- PRODUCT DISPLAY ---------------- #
with col1:
    st.subheader(":blue[💍 Available Jewellery]")
    products = [
        {"name": " 💍Diamond Ring", "price": 5000},
        {"name": " 📿Gold Necklace", "price": 3000},
        {"name": " 𓋜Silver Bracelet", "price": 1500},
        {"name": " 🌟Pearl Earrings", "price": 2000}
    ]
    for product in products:
        st.write(f"{product['name']} - ₹{product['price']}")
        if st.button(f"Add {product['name']} to Cart"):
            st.session_state.cart.append(product)
            st.success(f"{product['name']} added to cart!")
# ---------------- CART DISPLAY ---------------- #
with col2: 
    st.subheader(":green[🛒 Your Cart]")
    if st.session_state.cart:
        total = sum(item["price"] for item in st.session_state.cart)
        st.write(f"💰 Total: ₹{total}")
        for item in st.session_state.cart:
            st.write(f"{item['name']} - ₹{item['price']}")
        if st.button("Checkout"):
            st.success("Thank you for your purchase! 🎉😍")
            st.session_state.cart.clear()
    else:
        st.markdown(
        """
        <div style="background-color: #fdf2d0; padding: 15px; border-radius: 10px; border-left: 5px solid #D4AF37; text-align: center;">
            <p style="color: #856404; margin: 0; font-size: 18px; font-weight: 500;">
                Your cart is empty! 😢😢😢
            </p>
        </div>
        <br>
        """, 
        unsafe_allow_html=True
    )
