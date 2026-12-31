import streamlit as st
from PIL import Image
from doctor import check_plant

st.title("Garden Sewa – AI Plant Doctor")
st.write("Upload a photo of a sick leaf or plant to get quick care tips and the right Garden Sewa service.")

uploaded_file = st.file_uploader("Choose a plant photo", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    photo = Image.open(uploaded_file)
    st.image(photo, caption="Your plant photo", width=350)

    if st.button("Check Plant"):
        with st.spinner("Checking your plant..."):
            result = check_plant(photo)

        if result is None:
            st.error("All free AI servers are busy right now. Please try again in a minute.")
        elif result.is_plant_clear == False:
            st.warning("This photo is unclear or does not look like a plant.")
            st.write("**Tips:**")
            for tip in result.basic_tips:
                st.write(f"- {tip}")
            st.info(f"Recommended Service: **{result.recommended_service}**")
        else:
            st.subheader(f"Likely Issue: {result.issue}")
            st.write(f"**Confidence:** {result.confidence.upper()}")
            st.success(f"**Recommended Garden Sewa Service:** {result.recommended_service}")

            st.write("**Safe Care Tips:**")
            for tip in result.basic_tips:
                st.write(f"- {tip}")

            st.info(result.caution_note)