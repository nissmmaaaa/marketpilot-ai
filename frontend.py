import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="MarketPilot AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 MarketPilot AI")
st.subheader("Your AI-powered marketing campaign assistant")

st.write(
    "Turn your product ideas into structured marketing campaigns."
)

st.divider()

with st.form("campaign_form"):

    st.subheader("Create Your Campaign")

    product = st.text_input(
        "What is your product?",
        placeholder="Eco-friendly water bottle"
    )

    audience = st.text_input(
        "Who is your target audience?",
        placeholder="University students aged 18-25"
    )

    objective = st.selectbox(
        "What is your campaign objective?",
        [
            "Increase brand awareness",
            "Increase sales",
            "Generate leads",
            "Increase engagement",
            "Launch a new product"
        ]
    )

    submitted = st.form_submit_button(
        "Generate My Campaign 🚀",
        use_container_width=True
    )

if submitted:

    if not product.strip() or not audience.strip():
        st.error("Please enter both product and target audience.")

    else:
        try:
            with st.spinner("Creating your marketing campaign..."):

                create_response = requests.post(
                    f"{API_URL}/campaigns",
                    json={
                        "product": product,
                        "audience": audience,
                        "objective": objective
                    },
                    timeout=30
                )

                create_response.raise_for_status()

                campaign_id = create_response.json()["campaign_id"]

                generate_response = requests.post(
                    f"{API_URL}/campaigns/{campaign_id}/generate",
                    timeout=180
                )

                generate_response.raise_for_status()

                result = generate_response.json()

            st.success("Your campaign is ready!")

            st.subheader("📋 Campaign Strategy")
            st.write(result["strategy"])

            st.subheader("✨ Generated Marketing Content")
            st.markdown(result["generated_content"])

            st.divider()

            st.subheader("🔍 AI Quality Review")
            st.write("Decision:", result["review_decision"])
            st.write(result["review_notes"])

            st.caption(f"Campaign ID: {campaign_id}")

        except requests.exceptions.RequestException as e:
            st.error(f"Backend connection or API error: {e}")

        except (KeyError, ValueError):
            st.error("Unexpected API response. Check your backend.")