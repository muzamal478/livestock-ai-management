import streamlit as st
from PIL import Image

from src.breed_recommender import BreedRecommender
from src.disease_detector import DiseaseDetector


st.set_page_config(
    page_title="Livestock Management Platform",
    page_icon="🐔",
    layout="wide"
)

st.title("🐔 Livestock Management Platform")
st.write("AI-powered Chicken Breed Recommendation and Disease Detection")


@st.cache_resource
def load_breed_model():
    return BreedRecommender()


@st.cache_resource
def load_disease_model():
    return DiseaseDetector()


tab1, tab2 = st.tabs([
    "Breed Recommendation",
    "Disease Detection"
])


with tab1:
    st.header("Chicken Breed Recommendation")

    production_goal = st.selectbox(
        "Production Goal",
        ["eggs", "meat", "dual"]
    )

    housing_system = st.selectbox(
        "Housing System",
        ["cage", "barn", "free_range"]
    )

    climate_class = st.selectbox(
        "Climate Class",
        ["hot_arid", "hot_humid", "temperate"]
    )

    origin_climates = st.selectbox(
        "Origin Climate",
        [
            "hot_arid",
            "hot_humid",
            "temperate",
            "hot_arid;hot_humid"
        ]
    )

    temperature = st.number_input(
        "Mean Temperature (°C)",
        value=30.0
    )

    humidity = st.number_input(
        "Relative Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=60.0
    )

    if st.button("Recommend Breeds"):
        try:
            recommender = load_breed_model()

            results = recommender.recommend(
                production_goal,
                housing_system,
                climate_class,
                origin_climates,
                temperature,
                humidity
            )

            st.subheader("Top 5 Recommended Breeds")
            st.dataframe(results, use_container_width=True)

        except Exception as error:
            st.error(str(error))


with tab2:
    st.header("Chicken Disease Detection")

    uploaded_file = st.file_uploader(
        "Upload Chicken Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Chicken Image",
            width=350
        )

        if st.button("Detect Disease"):
            try:
                detector = load_disease_model()

                with open("uploaded_chicken.jpg", "wb") as file:
                    file.write(uploaded_file.getvalue())

                result = detector.predict(
                    "uploaded_chicken.jpg"
                )

                st.subheader("Detection Result")
                st.success(
                    f"Prediction: {result['disease']}"
                )

                st.metric(
                    "Confidence",
                    f"{result['confidence']}%"
                )

                st.write("All Class Predictions")
                st.json(result["all_predictions"])

                st.warning(
                    "AI predictions are preliminary. "
                    "Consult a veterinary professional "
                    "for confirmation and treatment."
                )

            except Exception as error:
                st.error(str(error))