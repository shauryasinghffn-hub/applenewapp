import streamlit as st
from openai import OpenAI

# 1. Page Configurations
st.set_page_config(page_title="MiniStore Live Support AI", page_icon="💬", layout="centered")
st.title("💬 MiniStore AI Customer Assistant")
st.write("Welcome to our smart customer portal. Ask me about our catalog details, orders, deliveries, or store policies!")

# 2. Connect to OpenAI Client via Encrypted Environment Secrets
try:
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
except Exception as e:
    st.error("Missing or invalid OpenAI API Key configured in your environment system properties.")
    st.stop()

# 3. Product Directory Catalog Reference Text Block
CATALOG_CONTEXT = """
MiniStore Available Inventory Catalog Details:
1. Quantum sound Pro Headphones - $199.99 [Category: Electronics]. Immersive noise-canceling over-ear wireless headphones with a 40-hour battery capacity.
2. AuraGlow Smart Desk Lamp - $49.99 [Category: Home Decor]. Minimalist LED desk lamp featuring adjustable ambient colors and integrated wireless smartphone charging.
3. Apex Ergonomic Office Chair - $289.50 [Category: Furniture]. Breathable mesh spine support lumbar structure optimized for high productivity and health.
4. Veloce Mechanical Keyboard - $119.00 [Category: Electronics]. Tactile linear red switches housed inside an anodized space-gray aluminum chassis with clean RGB layouts.
5. HydroStream Insulated Flask - $34.95 [Category: Fitness]. Double-wall vacuum-sealed stainless steel water bottle keeping liquids ice cold up to 24 hours.
6. Nordic Wool Throw Blanket - $75.00 [Category: Home Decor]. Woven with sustainable premium merino wool providing exceptional warmth and geometric aesthetics.
"""

# 4. Rigorous Guardrailed Corporate Persona Context System Setup
SYSTEM_PROMPT = f"""
You are a highly professional, helpful, and polite artificial customer service representative for the MiniStore digital boutique.

Here is our live store inventory data:
{CATALOG_CONTEXT}

Core Corporate Guidelines and Constraints:
- You possess deep knowledge concerning our specific products, pricing structures, order statuses, transit shipments, refund methods, processing rules, return routes, and payment frameworks.
- STRICTLY restrict your output advice to MiniStore operational domains (products, orders, shipment delivery tracking, refunds processing, returns, payment pathways).
- If a user prompts you regarding unrelated non-store queries (such as engineering math, global politics, generic code, pop culture, recipe tips, or life coaching), you must politely reject the context. Courteously guide them back to our retail infrastructure scopes.
- Maintain a warm, encouraging, brand-aligned posture throughout all conversational interactions. Keep responses crisp and actionable.
"""

# 5. Initialize Converging Persistent Conversation History Arrays
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = [
        {"role": "assistant", "content": "Hello! I am your MiniStore assistant. How can I help you today with our items, shipping, or return policies?"}
    ]

# 6. Render Extracted Chat History Components
for log in st.session_state.chat_messages:
    with st.chat_message(log["role"]):
        st.write(log["content"])

# 7. Orchestrate Streaming Live Message Input Flows
if user_query := st.chat_input("Enter your request here..."):
    # Output user prompt block immediately
    st.session_state.chat_messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.write(user_query)

    # Process and compile model contextual outputs via streaming response architecture
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_model_response = ""
        
        # Build comprehensive system memory array pipelines
        api_payload = [{"role": "system", "content": SYSTEM_PROMPT}] + [
            {"role": m["role"], "content": m["content"]} for m in st.session_state.chat_messages
        ]
        
        try:
            # Query the model utilizing the official upgraded chat endpoints
            completion_stream = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=api_payload,
                stream=True
            )
            
            for chunk in completion_stream:
                if chunk.choices[0].delta.content is not None:
                    full_model_response += chunk.choices[0].delta.content
                    message_placeholder.markdown(full_model_response + "▌")
            
            message_placeholder.markdown(full_model_response)
            # Append final full message response into history states array
            st.session_state.chat_messages.append({"role": "assistant", "content": full_model_response})
            
        except Exception as api_err:
            st.error(f"An unexpected processing error occurred while compiling AI outputs: {str(api_err)}")

# 8. Interactive Reset Utility Link Navigation Actions
st.markdown("---")
if st.button("⬅️ Return to Catalog Homepage"):
    st.switch_page("app.py")
