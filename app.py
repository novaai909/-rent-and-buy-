
import streamlit as st

st.set_page_config(
    page_title="RENT & BUY",
    page_icon="🛍️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f4f7f5;
}

.main-title {
    color: #174b3b;
    font-size: 38px;
    font-weight: 800;
}

.subtitle {
    color: #64748b;
    font-size: 17px;
}

div.stButton > button {
    background: #176b4a;
    color: white;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">RENT & BUY 🛍️</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Buy Smart. Rent Easy. Sell Anything.</div>',
    unsafe_allow_html=True
)

st.divider()

search = st.text_input(
    "🔎 Search products",
    placeholder="Search mobile, laptop, furniture..."
)

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🛒 BUY PRODUCTS", use_container_width=True):
        st.info("Buy section selected")

with col2:
    if st.button("🏠 RENT PRODUCTS", use_container_width=True):
        st.info("Rent section selected")

with col3:
    if st.button("➕ SELL YOUR PRODUCT", use_container_width=True):
        st.info("Sell section selected")

st.divider()

st.subheader("Explore Categories")

categories = [
    "📱 Electronics",
    "🛋️ Furniture",
    "📚 Books",
    "🚲 Sports",
    "👕 Fashion",
    "🏠 Home Appliances"
]

cols = st.columns(3)

for i, category in enumerate(categories):
    with cols[i % 3]:
        st.button(category, use_container_width=True)

st.divider()

st.subheader("Welcome to RENT & BUY")

st.write(
    "Discover products to buy or rent, "
    "or list your own products for others."
)

st.caption("© 2026 RENT & BUY | Marketplace")
