import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="MiniStore - Discover Modern Tech & Living",
    page_icon="🛒",
    layout="wide"
)

# 2. Inject Professional Custom CSS Style
st.markdown("""
<style>
    .main { background-color: #f9fbfd; }
    .product-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        margin-bottom: 25px;
        border: 1px solid #eef2f6;
    }
    .product-title { font-size: 20px; font-weight: 600; color: #1e293b; margin-bottom: 8px; }
    .product-price { font-size: 18px; font-weight: 700; color: #0ea5e9; margin-bottom: 12px; }
    .product-desc { font-size: 14px; color: #64748b; min-height: 60px; }
    .product-cat { font-size: 12px; color: #94a3b8; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px; }
    
    /* Floating Action Button Styling */
    .floating-container {
        position: fixed;
        bottom: 30px;
        right: 30px;
        z-index: 9999;
    }
</style>
""", unsafe_allow_html=True)

# 3. Complete Store Product Catalog
PRODUCTS = [
    {"id": 1, "name": "Quantum sound Pro Headphones", "price": 199.99, "category": "Electronics", "desc": "Immersive noise-canceling over-ear wireless headphones with a 40-hour battery capacity."},
    {"id": 2, "name": "AuraGlow Smart Desk Lamp", "price": 49.99, "category": "Home Decor", "desc": "Minimalist LED desk lamp featuring adjustable ambient colors and integrated wireless smartphone charging."},
    {"id": 3, "name": "Apex Ergonomic Office Chair", "price": 289.50, "category": "Furniture", "desc": "Breathable mesh spine support lumbar structure optimized for high productivity and health."},
    {"id": 4, "name": "Veloce Mechanical Keyboard", "price": 119.00, "category": "Electronics", "desc": "Tactile linear red switches housed inside an anodized space-gray aluminum chassis with clean RGB layouts."},
    {"id": 5, "name": "HydroStream Insulated Flask", "price": 34.95, "category": "Fitness", "desc": "Double-wall vacuum-sealed stainless steel water bottle keeping liquids ice cold up to 24 hours."},
    {"id": 6, "name": "Nordic Wool Throw Blanket", "price": 75.00, "category": "Home Decor", "desc": "Woven with sustainable premium merino wool providing exceptional warmth and geometric aesthetics."}
]

# 4. Initialize Shopping Cart Session State Array
if "cart" not in st.session_state:
    st.session_state.cart = []

# 5. Sidebar - Categories Filter & Cart Checkout Overview
st.sidebar.title("Filter & Bag")
selected_category = st.sidebar.selectbox("Explore Categories", ["All Departments", "Electronics", "Home Decor", "Furniture", "Fitness"])

st.sidebar.markdown("---")
st.sidebar.subheader("Shopping Cart Summary 🛒")
if not st.session_state.cart:
    st.sidebar.info("Your shopping bag is completely empty.")
else:
    running_total = 0
    for idx, item in enumerate(st.session_state.cart):
        st.sidebar.write(f"• **{item['name']}** - ${item['price']}")
        running_total += item['price']
    st.sidebar.markdown(f"### **Total Balance:** ${running_total:.2f}")
    if st.sidebar.button("Clear Bag", use_container_width=True):
        st.session_state.cart = []
        st.rerun()

# 6. Hero Context Layout
st.title("🛒 MiniStore Boutique")
st.subheader("Curated Premium Essentials for Modern Everyday Living")
st.markdown("Enjoy free priority shipping across the continent for orders totaling above $100.")
st.markdown("---")

# 7. Main Product Grid Construction
st.markdown("## Featured Catalog Elements")

# Filter products array dynamically 
filtered_products = [p for p in PRODUCTS if selected_category == "All Departments" or p["category"] == selected_category]

# Split grid view flexibly across 3 distinct columns
columns = st.columns(3)
for index, product in enumerate(filtered_products):
    col_slot = columns[index % 3]
    with col_slot:
        st.markdown(f"""
        <div class="product-card">
            <div class="product-cat">{product['category']}</div>
            <div class="product-title">{product['name']}</div>
            <div class="product-price">${product['price']:.2f}</div>
            <div class="product-desc">{product['desc']}</div>
        </div>
        """, unsafe_allow_html=True)
        # Separate unique widget click identification keys
        if st.button(f"Add to Bag", key=f"add_{product['id']}", use_container_width=True):
            st.session_state.cart.append(product)
            st.toast(f"Added {product['name']} to cart!")
            st.rerun()

# 8. Floating Support Button Area (Bottom-Right Positioning Interface)
st.markdown("""
    <div class="floating-container">
    </div>
""", unsafe_allow_html=True)

# Using sidebar pinning layout framework or an automated contextual CTA link to guarantee cross-device structural agility
st.markdown("---")
col_left, col_right = st.columns([5, 1])
with col_right:
    if st.button("💬 Chat Support", help="Need Help? Initiate Live Customer Support Chat Assistant", use_container_width=True, type="primary"):
        st.switch_page("pages/1_Support_Chatbot.py")
