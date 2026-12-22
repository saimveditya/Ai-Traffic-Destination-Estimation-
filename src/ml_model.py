#Machine Learning Model


from pathlib import Path

import joblib
import pandas as pd
import tempfile
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================================================
# PATHS
# ==========================================================

DATASET_PATH = Path("data/raw/traffic_incidents_dataset.csv")

MODEL_DIR = Path("models")
MODEL_DIR.mkdir(parents=True, exist_ok=True)

FIGURES_DIR = Path("outputs/figures")
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "congestion_model.pkl"
ENCODER_PATH = MODEL_DIR / "label_encoders.pkl"


# ==========================================================
# LOAD DATASET
# ==========================================================

def load_dataset() -> pd.DataFrame:
    #Load the traffic incident dataset.


    try:
        return pd.read_csv(DATASET_PATH)

    except FileNotFoundError:
        print(f"\nError: Dataset not found at '{DATASET_PATH}'.")
        raise

    except Exception as error:
        print(f"\nUnexpected Error: {error}")
        raise


# ==========================================================
# FEATURE SELECTION
# ==========================================================

def select_features(df: pd.DataFrame):
    #Select features and target variable.

    features = [
        "vehicle_count",
        "blocked_lanes",
        "road_type",
        "incident_type",
        "source",
        "time_window",
        "severity",
    ]

    target = "congestion_level"

    X = df[features].copy()
    y = df[target].copy()

    return X, y


# ==========================================================
# LABEL ENCODING
# ==========================================================

def encode_features(
    X: pd.DataFrame,
    y: pd.Series,
):
    
    #Encode categorical features.


    label_encoders = {}

    categorical_columns = [
        "road_type",
        "incident_type",
        "source",
        "time_window",
        "severity",
    ]

    for column in categorical_columns:

        encoder = LabelEncoder()

        X[column] = encoder.fit_transform(
            X[column]
        )

        label_encoders[column] = encoder

    target_encoder = LabelEncoder()

    y = target_encoder.fit_transform(y)

    label_encoders["congestion_level"] = target_encoder

    return X, y, label_encoders


# ==========================================================
# PREPROCESSING PIPELINE
# ==========================================================

def preprocess_data():
    #Load dataset and perform preprocessing.


    df = load_dataset()

    print("\nDataset Loaded Successfully")
    print(f"Dataset Shape : {df.shape}")

    X, y = select_features(df)

    X, y, label_encoders = encode_features(
        X,
        y,
    )

    print("Feature Selection Completed")

    print("Label Encoding Completed")

    return X, y, label_encoders
# ==========================================================
# TRAIN TEST SPLIT
# ==========================================================

def split_dataset(
    X: pd.DataFrame,
    y,
):
    #Split the dataset into training and testing sets.


    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    print("\nTrain-Test Split Completed")
    print(f"Training Samples : {len(X_train)}")
    print(f"Testing Samples  : {len(X_test)}")

    return X_train, X_test, y_train, y_test


# ==========================================================
# MODEL TRAINING
# ==========================================================

def train_model(
    X_train: pd.DataFrame,
    y_train,
):

    #Train the Random Forest classifier.

    model = RandomForestClassifier(
        n_estimators=200,
        criterion="gini",
        max_depth=None,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced",
    )

    model.fit(
        X_train,
        y_train,
    )

    print("\nRandom Forest Model Trained Successfully")

    return model


# ==========================================================
# MODEL PREDICTION
# ==========================================================

def predict(
    model: RandomForestClassifier,
    X_test: pd.DataFrame,
):
    #Generate predictions using the trained model.


    predictions = model.predict(X_test)

    print("Prediction Completed")

    return predictions
# ==========================================================
# MODEL EVALUATION
# ==========================================================

def evaluate_model(
    model: RandomForestClassifier,
    X_test: pd.DataFrame,
    y_test,
    predictions,
    label_encoders,
):
    
    #Evaluate the trained Random Forest model.
    

    accuracy = accuracy_score(
        y_test,
        predictions,
    )

    precision = precision_score(
        y_test,
        predictions,
        average="weighted",
    )

    recall = recall_score(
        y_test,
        predictions,
        average="weighted",
    )

    f1 = f1_score(
        y_test,
        predictions,
        average="weighted",
    )

    print("\n" + "=" * 60)
    print("MODEL EVALUATION")
    print("=" * 60)

    print(f"\nAccuracy  : {accuracy:.4f}")
    print(f"Precision : {precision:.4f}")
    print(f"Recall    : {recall:.4f}")
    print(f"F1 Score  : {f1:.4f}")

    class_names = (
        label_encoders["congestion_level"]
        .classes_
    )

    print("\nClassification Report")
    print("-" * 60)

    print(
        classification_report(
            y_test,
            predictions,
            target_names=class_names,
            zero_division=0,
        )
    )

    return accuracy


# ==========================================================
# CONFUSION MATRIX
# ==========================================================

def plot_confusion_matrix(
    y_test,
    predictions,
    label_encoders,
):
    #Plot confusion matrix.
    

    class_names = (
        label_encoders["congestion_level"]
        .classes_
    )

    cm = confusion_matrix(
        y_test,
        predictions,
    )

    plt.figure(figsize=(8, 6))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=class_names,
        yticklabels=class_names,
    )

    plt.title(
        "Confusion Matrix",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Predicted Label")
    plt.ylabel("True Label")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "confusion_matrix.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nConfusion Matrix Saved")


# ==========================================================
# FEATURE IMPORTANCE
# ==========================================================

def plot_feature_importance(
    model: RandomForestClassifier,
    X: pd.DataFrame,
):

    #Plot feature importance.

    importance = pd.DataFrame(
        {
            "Feature": X.columns,
            "Importance": model.feature_importances_,
        }
    )

    importance = importance.sort_values(
        by="Importance",
        ascending=False,
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
    data=importance,
    x="Importance",
    y="Feature",
    hue="Feature",
    palette="viridis",
    legend=False,
)

    plt.title(
        "Feature Importance",
        fontsize=14,
        fontweight="bold",
    )

    plt.xlabel("Importance Score")
    plt.ylabel("Feature")

    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / "feature_importance.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.show()

    print("\nFeature Importance Saved")
# ==========================================================
# SAVE MODEL
# ==========================================================

def save_model(
    model: RandomForestClassifier,
    label_encoders,
):
    
    #Save the trained model and label encoders.

    joblib.dump(
        model,
        MODEL_PATH,
    )

    joblib.dump(
        label_encoders,
        ENCODER_PATH,
    )

    print("\nModel Saved Successfully")
    print(f"Model Path    : {MODEL_PATH}")

    print("\nLabel Encoders Saved Successfully")
    print(f"Encoder Path  : {ENCODER_PATH}")


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def main():
    #Execute the complete machine learning pipeline.


    print("=" * 70)
    print("UrbanFlow-AI : Traffic Congestion Prediction Model")
    print("=" * 70)

    # ------------------------------------------------------
    # Data Preprocessing
    # ------------------------------------------------------

    X, y, label_encoders = preprocess_data()

    # ------------------------------------------------------
    # Train-Test Split
    # ------------------------------------------------------

    X_train, X_test, y_train, y_test = split_dataset(
        X,
        y,
    )

    # ------------------------------------------------------
    # Model Training
    # ------------------------------------------------------

    model = train_model(
        X_train,
        y_train,
    )

    # ------------------------------------------------------
    # Prediction
    # ------------------------------------------------------

    predictions = predict(
        model,
        X_test,
    )

    # ------------------------------------------------------
    # Evaluation
    # ------------------------------------------------------

    accuracy = evaluate_model(
        model,
        X_test,
        y_test,
        predictions,
        label_encoders,
    )

    # ------------------------------------------------------
    # Visualizations
    # ------------------------------------------------------

    plot_confusion_matrix(
        y_test,
        predictions,
        label_encoders,
    )

    plot_feature_importance(
        model,
        X,
    )

    # ------------------------------------------------------
    # Save Model
    # ------------------------------------------------------

    save_model(
        model,
        label_encoders,
    )

    # ------------------------------------------------------
    # Final Summary
    # ------------------------------------------------------

    print("\n" + "=" * 70)
    print("MODEL TRAINING COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print("\nTraining Summary")
    print("-" * 70)

    print(f"Dataset Shape           : {X.shape}")

    print(f"Training Samples        : {len(X_train)}")

    print(f"Testing Samples         : {len(X_test)}")

    print(f"Features Used           : {len(X.columns)}")

    print(f"Target Variable         : congestion_level")

    print(f"Model                   : Random Forest Classifier")

    print(f"Accuracy                : {accuracy:.4f}")

    print(f"Model Saved             : {MODEL_PATH}")

    print(f"Encoders Saved          : {ENCODER_PATH}")

    print(f"Figures Saved           : {FIGURES_DIR}")

    print("\nUrbanFlow-AI Machine Learning Pipeline Completed.")

    print("=" * 70)

# ==========================================================
# STREAMLIT SUPPORT
# ==========================================================

_cached_model = None


def get_model():
    """
    Load the YOLO model only once.
    Used by the Streamlit application.
    """

    global _cached_model

    if _cached_model is None:
        _cached_model = load_model()

    return _cached_model


def detect_image(image_path):
    #Detect vehicles in a single image.

    model = get_model()

    results = model(
        str(image_path),
        classes=YOLO_CLASS_IDS,
        imgsz=IMAGE_SIZE,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False,
    )

    result = results[0]

    counts, total = count_vehicles(result)

    density = estimate_density(total)

    annotated_image = result.plot(
        labels=True,
        boxes=True,
        conf=False,
    )

    return annotated_image, counts, total, density


def detect_video(video_path):
    
    #Detect vehicles in a single video.


    model = get_model()

    video_path = Path(video_path)

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        raise RuntimeError("Unable to open uploaded video.")

    fps = cap.get(cv2.CAP_PROP_FPS)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    output_path = Path(
        tempfile.gettempdir()
    ) / f"{video_path.stem}_processed.mp4"

    writer = cv2.VideoWriter(
        str(output_path),
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (width, height),
    )

    latest_counts = {
        "Car": 0,
        "Bus": 0,
        "Truck": 0,
        "Motorcycle": 0,
        "Bicycle": 0,
    }

    latest_total = 0

    latest_density = "Low"

    frame_count = 0

    last_annotated_frame = None

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame_count += 1

        if frame_count % FRAME_SKIP != 0:

            if last_annotated_frame is not None:
                writer.write(last_annotated_frame)
            else:
                writer.write(frame)

            continue

        results = model(
            frame,
            classes=YOLO_CLASS_IDS,
            imgsz=IMAGE_SIZE,
            conf=CONFIDENCE_THRESHOLD,
            verbose=False,
        )

        result = results[0]

        latest_counts, latest_total = count_vehicles(result)

        latest_density = estimate_density(latest_total)

        annotated_frame = result.plot(
            labels=True,
            boxes=True,
            conf=False,
        )

        cv2.putText(
            annotated_frame,
            f"Vehicles : {latest_total}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        cv2.putText(
            annotated_frame,
            f"Density : {latest_density}",
            (20, 75),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        last_annotated_frame = annotated_frame.copy()

        writer.write(annotated_frame)

    cap.release()

    writer.release()

    clear_memory()

    return output_path, latest_counts, latest_total, latest_density
# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()