import cv2
import torch
from ultralytics import YOLO

# Load the pre-trained model from Hugging Face
# model = YOLO('https://huggingface.co/foduucom/plant-leaf-detection-and-classification/resolve/main/best.pt')
model = YOLO('https://huggingface.co/turhancan97/yolov8-segment-trash-detection/resolve/main/yolov8m-seg.pt')
# model = YOLO('https://huggingface.co/foduucom/plant-leaf-detection-and-classification/blob/main/best.pt')

# Initialize the webcam (0 is default camera)
cap = cv2.VideoCapture(2)

# Check if the webcam is open
if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

# Loop to capture video frames
while True:
    # Read frame-by-frame from webcam
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to grab frame")
        break

    # Resize frame to the required input size (640x640 for YOLOv8)
    resized_frame = cv2.resize(frame, (640, 640))

    # Convert frame to RGB for YOLOv8
    rgb_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2RGB)

    # Perform inference on the frame
    results = model(rgb_frame)

    # Extract bounding boxes and labels
    boxes = results[0].boxes  # Boxes for the first image (we're dealing with one frame at a time)
    detections = boxes.data  # [x1, y1, x2, y2, confidence, class]

    # Check if there are any detected leaves
    leaf_present = False
    for det in detections:
        # If confidence is above a threshold (e.g., 0.5), consider it as a leaf
        if det[4] > 0.5:  # confidence threshold (you can adjust this)
            leaf_present = True
            x1, y1, x2, y2 = map(int, det[:4])
            # Draw bounding box on the frame
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"Leaf Detected", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # Display message if leaf is detected
    if leaf_present:
        print("Leaf detected on the ground!")
    else:
        print("No leaf detected.")

    # Show the frame with bounding boxes
    cv2.imshow('Leaf Detection', frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the webcam and close OpenCV windows
cap.release()
cv2.destroyAllWindows()