#Vehicle Detection & Traffic Density Estimation


# ==========================================================
# IMPORTS
# ==========================================================

from pathlib import Path
import gc
import cv2
import torch
from ultralytics import YOLO


# ==========================================================
# PROJECT PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

IMAGE_DIR = PROJECT_ROOT / "data" / "ai_images" / "images"
VIDEO_DIR = PROJECT_ROOT / "data" / "ai_images" / "videos"

MODEL_PATH = PROJECT_ROOT / "models" / "yolov8n.pt"

OUTPUT_DIR = PROJECT_ROOT / "outputs" / "detections"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================================
# YOLO CONFIGURATION
# ==========================================================

# COCO Vehicle Classes
VEHICLE_CLASSES = {
    1: "Bicycle",
    2: "Car",
    3: "Motorcycle",
    5: "Bus",
    7: "Truck",
}

YOLO_CLASS_IDS = list(VEHICLE_CLASSES.keys())


# ==========================================================
# PROCESSING CONFIGURATION
# ==========================================================

# Small batch size to reduce GPU memory usage
IMAGE_BATCH_SIZE = 2

# Process every alternate frame
FRAME_SKIP = 2

CONFIDENCE_THRESHOLD = 0.30

IMAGE_SIZE = 640

# Keep generated videos small enough for a browser session.  Writing annotated
# 4K frames can create hundreds of MB of media, which often makes Streamlit's
# frontend disconnect while it is trying to load the result.
MAX_OUTPUT_WIDTH = 1280
MAX_OUTPUT_HEIGHT = 720
MAX_OUTPUT_FPS = 15.0


# ==========================================================
# LOAD MODEL
# ==========================================================

def load_model():

    #Load the pretrained YOLOv8 model.


    print("\nLoading YOLOv8 Model...")

    if MODEL_PATH.exists():
        model = YOLO(str(MODEL_PATH))
    else:
        print("Model not found.")
        print("Downloading YOLOv8n...")
        model = YOLO("yolov8n.pt")

    device = "cuda" if torch.cuda.is_available() else "cpu"

    model.to(device)

    print(f"Device : {device.upper()}")

    return model


# ==========================================================
# MEMORY MANAGEMENT
# ==========================================================

def clear_memory():
    #Clear RAM and GPU cache.


    gc.collect()

    if torch.cuda.is_available():
        torch.cuda.empty_cache()


# ==========================================================
# TRAFFIC DENSITY
# ==========================================================

def estimate_density(vehicle_count):
    #Estimate traffic density.
    

    if vehicle_count <= 10:
        return "Low"

    if vehicle_count <= 25:
        return "Medium"

    if vehicle_count <= 45:
        return "High"

    return "Very High"


# ==========================================================
# COUNT VEHICLES
# ==========================================================

def count_vehicles(result):
    #Count detected vehicles.
    

    counts = {
        "Car": 0,
        "Bus": 0,
        "Truck": 0,
        "Motorcycle": 0,
        "Bicycle": 0,
    }

    if result.boxes is None:
        return counts, 0

    for box in result.boxes:

        class_id = int(box.cls.item())

        if class_id in VEHICLE_CLASSES:
            vehicle = VEHICLE_CLASSES[class_id]
            counts[vehicle] += 1

    total = sum(counts.values())

    return counts, total


# ==========================================================
# PROCESS SINGLE IMAGE
# ==========================================================

def process_image(model, image_path):
    #Process one image.
    

    result = model(
        str(image_path),
        classes=YOLO_CLASS_IDS,
        imgsz=IMAGE_SIZE,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False,
    )[0]

    counts, total = count_vehicles(result)

    density = estimate_density(total)

    annotated_image = result.plot(
        labels=True,
        boxes=True,
        conf=False,
    )

    output_path = OUTPUT_DIR / f"{image_path.stem}_detected.jpg"

    cv2.imwrite(
        str(output_path),
        annotated_image,
    )

    print("\n" + "=" * 60)
    print(f"Image : {image_path.name}")
    print("=" * 60)

    for vehicle, value in counts.items():
        print(f"{vehicle:<12}: {value}")

    print("-" * 60)
    print(f"Total Vehicles : {total}")
    print(f"Traffic Density: {density}")
    print(f"Saved To       : {output_path}")

    clear_memory()


# ==========================================================
# PROCESS ALL IMAGES
# ==========================================================

def process_images(model):
    #Process every image in the images folder.
    

    image_extensions = {
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".webp",
    }

    image_paths = sorted(
        [
            image
            for image in IMAGE_DIR.iterdir()
            if image.suffix.lower() in image_extensions
        ]
    )

    if not image_paths:
        print("\nNo images found.")
        return

    print("\n" + "=" * 60)
    print("IMAGE PROCESSING")
    print("=" * 60)

    print(f"Total Images : {len(image_paths)}")

    for image_path in image_paths:
        process_image(model, image_path)

    clear_memory()

    print("\nAll images processed successfully.")
# ==========================================================
# PROCESS SINGLE VIDEO
# ==========================================================

def process_video(model, video_path):
    #Process one video.
    

    video_path = Path(video_path)

    print("\n" + "=" * 60)
    print(f"Processing Video : {video_path.name}")
    print("=" * 60)

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        print("Unable to open video.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    if width <= 0 or height <= 0:
        cap.release()
        raise ValueError("The uploaded video has invalid dimensions.")

    if fps <= 0:
        fps = MAX_OUTPUT_FPS

    scale = min(
        1.0,
        MAX_OUTPUT_WIDTH / width,
        MAX_OUTPUT_HEIGHT / height,
    )
    output_size = (
        max(2, int(width * scale) // 2 * 2),
        max(2, int(height * scale) // 2 * 2),
    )
    output_fps = min(fps, MAX_OUTPUT_FPS)

    output_path = OUTPUT_DIR / f"{video_path.stem}_detected.mp4"

    writer = cv2.VideoWriter(
        str(output_path),
        cv2.VideoWriter_fourcc(*"mp4v"),
        output_fps,
        output_size,
    )

    if not writer.isOpened():
        cap.release()
        raise RuntimeError("Could not create the processed video file.")

    frame_count = 0

    latest_counts = {
        "Car": 0,
        "Bus": 0,
        "Truck": 0,
        "Motorcycle": 0,
        "Bicycle": 0,
    }

    latest_total = 0
    latest_density = "Low"

    last_frame = None

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame_count += 1

        # Skip alternate frames
        if frame_count % FRAME_SKIP != 0:

            frame_to_write = last_frame if last_frame is not None else frame
            writer.write(cv2.resize(frame_to_write, output_size))

            continue

        result = model(
            frame,
            classes=YOLO_CLASS_IDS,
            imgsz=IMAGE_SIZE,
            conf=CONFIDENCE_THRESHOLD,
            verbose=False,
        )[0]

        latest_counts, latest_total = count_vehicles(result)

        latest_density = estimate_density(latest_total)

        annotated = result.plot(
            labels=True,
            boxes=True,
            conf=False,
        )

        cv2.putText(
            annotated,
            f"Vehicles : {latest_total}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        cv2.putText(
            annotated,
            f"Density : {latest_density}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2,
        )

        last_frame = annotated.copy()

        writer.write(cv2.resize(annotated, output_size))

    cap.release()
    writer.release()

    clear_memory()

    print("\nVideo completed.")
    print(f"Saved To : {output_path}")


# ==========================================================
# PROCESS ALL VIDEOS
# ==========================================================

def process_videos(model):
    #Process every video.
    

    video_extensions = {
        ".mp4",
        ".avi",
        ".mov",
        ".mkv",
    }

    video_paths = sorted(
        [
            video
            for video in VIDEO_DIR.iterdir()
            if video.suffix.lower() in video_extensions
        ]
    )

    if not video_paths:
        print("\nNo videos found.")
        return

    print("\n" + "=" * 60)
    print("VIDEO PROCESSING")
    print("=" * 60)

    print(f"Total Videos : {len(video_paths)}")

    for video_path in video_paths:
        process_video(model, video_path)

    clear_memory()

    print("\nAll videos processed successfully.")


# ==========================================================
# STREAMLIT IMAGE DETECTION
# ==========================================================

def detect_image(model, image_path):
    """
    Detect vehicles from one uploaded image.
    Used by Streamlit.
    """

    result = model(
        str(image_path),
        classes=YOLO_CLASS_IDS,
        imgsz=IMAGE_SIZE,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False,
    )[0]

    counts, total = count_vehicles(result)

    density = estimate_density(total)

    annotated = result.plot(
        labels=True,
        boxes=True,
        conf=False,
    )

    clear_memory()

    return annotated, counts, total, density


# ==========================================================
# STREAMLIT VIDEO DETECTION
# ==========================================================

def detect_video(model, video_path):
    """
    Detect vehicles from one uploaded video.
    Used by Streamlit.
    """

    video_path = Path(video_path)

    process_video(model, video_path)

    clear_memory()

    output_path = OUTPUT_DIR / f"{video_path.stem}_detected.mp4"

    return output_path
# ==========================================================
# MAIN FUNCTION
# ==========================================================

def main():
    #Execute the complete Vehicle Detection Pipeline.
    

    print("=" * 70)
    print("UrbanFlow-AI : Vehicle Detection & Traffic Density Estimation")
    print("=" * 70)

    # ------------------------------------------------------
    # Load YOLO Model
    # ------------------------------------------------------

    model = load_model()

    # ------------------------------------------------------
    # Process Images
    # ------------------------------------------------------

    process_images(model)

    # ------------------------------------------------------
    # Process Videos
    # ------------------------------------------------------

    process_videos(model)

    # ------------------------------------------------------
    # Cleanup
    # ------------------------------------------------------

    clear_memory()

    print("\n" + "=" * 70)
    print("PHASE 5 COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print("\nSummary")
    print("-" * 70)

    print(f"Images Folder : {IMAGE_DIR}")
    print(f"Videos Folder : {VIDEO_DIR}")
    print(f"Output Folder : {OUTPUT_DIR}")
    print(f"Model Used    : {MODEL_PATH.name}")
    print(f"Frame Skip    : {FRAME_SKIP}")
    print(f"Confidence    : {CONFIDENCE_THRESHOLD}")
    print(f"Image Size    : {IMAGE_SIZE}")

    print("\nVehicle Classes")

    for vehicle in VEHICLE_CLASSES.values():
        print(f"• {vehicle}")

    print("\nAll detections completed successfully.")

    print("=" * 70)


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()
