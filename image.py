import streamlit as st
import google.generativeai as genai
from PIL import Image

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="🍎 Podhapedia",
    page_icon="🥻",
    layout="wide"
)

st.title("🍎 Podhapedia")
st.write("Upload a image and get insights using Gemini 3.6 Flash.")

# -----------------------------
# Gemini API Configuration
# -----------------------------
GOOGLE_API_KEY = "AQ.Ab8RN6JRLpsOnsl6bwrHLuspj-76QL3g58FHnZR3VvYC8h-i5g"

genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-3.6-flash")

# -----------------------------
# Image Upload
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload a Image",
    type=["jpg", "jpeg", "png"]
)

# -----------------------------
# Analyze Button
# -----------------------------
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.image(image, caption="Uploaded Image", use_container_width=True)

    with col2:

        if st.button("Analyze Image"):

            with st.spinner("Analyzing image..."):

                prompt = """
                You are an AI botanical identification and plant-care assistant.

                Analyze the uploaded plant image.

                Identify the plant as accurately as possible.

                Provide:

                1. Common name
                2. Scientific name
                3. Plant family
                4. Identification confidence
                5. Indoor/outdoor suitability
                6. Sunlight requirements
                7. Watering requirements
                8. Soil requirements
                9. Temperature preferences
                10. Humidity requirements
                11. Fertilizer requirements
                12. Pruning requirements
                13. Common problems
                14. Basic care instructions
                15. Pet or human toxicity information only if confidently known

                If exact identification is uncertain, provide the top likely possibilities and explain what additional information would help.

                OUTPUT FORMAT:

                ## 🌿 Plant Identification
                Common Name:
                Scientific Name:
                Family:
                Confidence:

                ## ☀️ Light
                ...

                ## 💧 Water
                ...

                ## 🪴 Soil
                ...

                ## 🌡️ Temperature & Humidity
                ...

                ## 🌱 Fertilization
                ...

                ## ✂️ Pruning
                ...

                ## ⚠️ Common Problems
                | Problem | Possible Cause | Basic Action |
                |---|---|---|

                ## 📋 Care Routine
                ...

                IMPORTANT:
                Do not claim exact species identification when visual evidence is insufficient.
                """

                response = model.generate_content(
                    [prompt, image]
                )

                st.subheader("Analysis Result")
                st.write(response.text)

