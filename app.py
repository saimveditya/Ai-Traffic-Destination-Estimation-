"""
==============================================================
UrbanFlow-AI
Phase 6 : Streamlit Dashboard
==============================================================

IBM PBEL Project
"""

# ==========================================================
# IMPORTS
# ==========================================================

from pathlib import Path
import tempfile
import cv2
import joblib
import streamlit as st

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="UrbanFlow-AI",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================================
# PROJECT PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent

MODEL_DIR = PROJECT_ROOT / "models"

MODEL_PATH = MODEL_DIR / "congestion_model.pkl"

ENCODER_PATH = MODEL_DIR / "label_encoders.pkl"

# ==========================================================
# LOAD ML MODEL
# ==========================================================

#@st.cache_resource
def load_ml_model():

    print("Loading congestion_model.pkl...")
    model = joblib.load(MODEL_PATH)
    print("✓ congestion_model.pkl loaded")

    print("Loading label_encoders.pkl...")
    encoders = joblib.load(ENCODER_PATH)
    print("✓ label_encoders.pkl loaded")

    return model, encoders


# ==========================================================
# LOAD YOLO MODEL
# ==========================================================

#@st.cache_resource
def load_yolo():
    """
    Load YOLO model only once.
    """

    # Keep the optional computer-vision stack out of the initial dashboard
    # import.  A missing or still-installing YOLO dependency must not take the
    # congestion-prediction page offline.
    from src.vehicle_counter import load_model

    return load_model()


print("=" * 50)
print("Before load_ml_model()")

ml_model, encoders = load_ml_model()

print("After load_ml_model()")
print("=" * 50)

# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.title("🚦 UrbanFlow-AI")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "📊 Congestion Prediction",
        "🚗 Vehicle Detection",
    ],
)

st.sidebar.markdown("---")

# ==========================================================
# PAGE HEADER
# ==========================================================

st.title("🚦 UrbanFlow-AI")

st.caption(
    "AI Powered Traffic Congestion Prediction & Vehicle Detection System"
)

# ==========================================================
# CONGESTION PREDICTION
# ==========================================================

def predict_congestion(
    vehicle_count,
    blocked_lanes,
    road_type,
    incident_type,
    source,
    time_window,
    severity,
):
    """
    Predict congestion level.
    """

    input_data = [
        [
            vehicle_count,
            blocked_lanes,
            encoders["road_type"].transform([road_type])[0],
            encoders["incident_type"].transform([incident_type])[0],
            encoders["source"].transform([source])[0],
            encoders["time_window"].transform([time_window])[0],
            encoders["severity"].transform([severity])[0],
        ]
    ]

    prediction = ml_model.predict(input_data)[0]

    return encoders["congestion_level"].inverse_transform(
        [prediction]
    )[0]


# ==========================================================
# CONGESTION PAGE
# ==========================================================

if page == "📊 Congestion Prediction":

    st.header("📊 Traffic Congestion Prediction")

    col1, col2 = st.columns(2)

    with col1:

        vehicle_count = st.number_input(
            "Vehicle Count",
            min_value=0,
            value=10,
        )

        blocked_lanes = st.number_input(
            "Blocked Lanes",
            min_value=0,
            value=1,
        )

        road_type = st.selectbox(
            "Road Type",
            encoders["road_type"].classes_,
        )

        incident_type = st.selectbox(
            "Incident Type",
            encoders["incident_type"].classes_,
        )

    with col2:

        source = st.selectbox(
            "Source",
            encoders["source"].classes_,
        )

        time_window = st.selectbox(
            "Time Window",
            encoders["time_window"].classes_,
        )

        severity = st.selectbox(
            "Severity",
            encoders["severity"].classes_,
        )

    st.write("")

    if st.button(
        "🚦 Predict Congestion",
        use_container_width=True,
    ):

        prediction = predict_congestion(
            vehicle_count,
            blocked_lanes,
            road_type,
            incident_type,
            source,
            time_window,
            severity,
        )

        st.divider()

        if prediction.lower() == "low":

            st.success(
                f"🟢 Predicted Congestion : {prediction}"
            )

        elif prediction.lower() == "medium":

            st.warning(
                f"🟡 Predicted Congestion : {prediction}"
            )

        elif prediction.lower() == "high":

            st.error(
                f"🔴 Predicted Congestion : {prediction}"
            )

        else:

            st.error(
                f"🚨 Predicted Congestion : {prediction}"
            )
# ==========================================================
# VEHICLE DETECTION PAGE
# ==========================================================

elif page == "🚗 Vehicle Detection":

    st.header("🚗 Vehicle Detection")

    detection_mode = st.radio(
        "Select Detection Type",
        [
            "📷 Image",
            "🎥 Video",
        ],
        horizontal=True,
    )

    # Load the cached detector only when the user requests a detection.  This
    # keeps the dashboard responsive when users only need predictions.
    yolo_model = None

    # ======================================================
    # IMAGE DETECTION
    # ======================================================

    if detection_mode == "📷 Image":

        uploaded_image = st.file_uploader(
            "Upload a Traffic Image",
            type=["jpg", "jpeg", "png"],
        )

        if uploaded_image is not None:

            st.subheader("Original Image")
            st.image(
                uploaded_image,
                use_container_width=True,
            )

            if st.button(
                "🚗 Detect Vehicles",
                use_container_width=True,
            ):

                temp_path = None
                with st.spinner("Running YOLO Detection..."):

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".jpg",
                    ) as temp_file:

                        temp_file.write(uploaded_image.read())

                        temp_path = temp_file.name

                    try:
                        yolo_model = load_yolo()
                        from src.vehicle_counter import detect_image

                        annotated_image, counts, total, density = detect_image(
                            yolo_model,
                            temp_path,
                        )
                    finally:
                        if temp_path:
                            Path(temp_path).unlink(missing_ok=True)

                st.divider()

                st.subheader("Detection Result")

                annotated_rgb = cv2.cvtColor(
                    annotated_image,
                    cv2.COLOR_BGR2RGB,
                )

                st.image(
                    annotated_rgb,
                    use_container_width=True,
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "🚗 Vehicles Detected",
                        total,
                    )

                with col2:

                    st.metric(
                        "🚦 Traffic Density",
                        density,
                    )

                st.subheader("Vehicle-wise Count")

                if len(counts) == 0:

                    st.info("No vehicles detected.")

                else:

                    metric_columns = st.columns(
                        min(4, len(counts))
                    )

                    for index, (vehicle, value) in enumerate(
                        counts.items()
                    ):

                        metric_columns[
                            index % len(metric_columns)
                        ].metric(
                            vehicle.title(),
                            value,
                        )

                success, encoded_image = cv2.imencode(
                    ".jpg",
                    annotated_image,
                )

                if success:

                    st.download_button(
                        label="📥 Download Annotated Image",
                        data=encoded_image.tobytes(),
                        file_name="vehicle_detection.jpg",
                        mime="image/jpeg",
                        use_container_width=True,
                    )

    # ======================================================
    # VIDEO DETECTION
    # ======================================================

    else:

        uploaded_video = st.file_uploader(
            "Upload a Traffic Video",
            type=["mp4", "avi", "mov"],
        )

        if uploaded_video is not None:

            st.video(uploaded_video)

            max_upload_bytes = 100 * 1024 * 1024
            if uploaded_video.size > max_upload_bytes:
                st.error("Please upload a video smaller than 100 MB.")
                st.stop()

            if st.button(
                "🎥 Detect Vehicles",
                use_container_width=True,
            ):

                input_path = None
                with st.spinner(
                    "Processing video...\nThis may take a few minutes."
                ):

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".mp4",
                    ) as temp_video:

                        temp_video.write(uploaded_video.read())

                        input_path = temp_video.name

                    try:
                        yolo_model = load_yolo()
                        from src.vehicle_counter import detect_video

                        output_path = detect_video(
                            yolo_model,
                            input_path,
                        )
                    finally:
                        if input_path:
                            Path(input_path).unlink(missing_ok=True)

                st.divider()

                st.success(
                    "Video processed successfully."
                )

                # Stream from disk to avoid holding a second full video copy
                # in the Streamlit process while the browser loads the result.
                st.video(str(output_path))

                with open(output_path, "rb") as video_file:
                    st.download_button(
                        label="📥 Download Processed Video",
                        data=video_file,
                        file_name="vehicle_detection.mp4",
                        mime="video/mp4",
                        use_container_width=True,
                    )
