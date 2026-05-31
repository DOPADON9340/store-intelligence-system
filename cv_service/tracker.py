from datetime import datetime
import cv2
import numpy as np
import supervision as sv
from ultralytics import YOLO
from event_store import save_event
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from backend import store_state


# --- Configuration ---
VIDEO_PATH = "../data/store.mp4"
QUEUE_X1, QUEUE_Y1 = 900, 250
QUEUE_X2, QUEUE_Y2 = 1300, 700

# --- Initialization ---
model = YOLO("yolov8n.pt")
tracker = sv.ByteTrack()
cap = cv2.VideoCapture(VIDEO_PATH)

entries = 0
exits = 0
queue_count = 0

last_positions = {}
counted_entry = set()
counted_exit = set()
entry_times = {}
all_positions = []

frame_width = 0
frame_height = 0
last_frame = None

# --- Main Video Processing Loop ---
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Maintain a copy of the raw frame for the final heatmap overlay
    last_frame = frame.copy()

    frame_height, frame_width = frame.shape[:2]
    LINE_Y = frame_height // 2

    # Inference & Class Filtering (Class 0 is 'person' in COCO)
    result = model(frame, verbose=False)[0]
    detections = sv.Detections.from_ultralytics(result)
    detections = detections[detections.class_id == 0]
    detections = tracker.update_with_detections(detections)

    # Reset queue counter for current frame evaluation
    queue_count = 0

    # Draw Static UI Zones (Line & Queue Bounding Box)
    cv2.line(frame, (0, LINE_Y), (frame_width, LINE_Y), (0, 0, 255), 3)
    cv2.rectangle(frame, (QUEUE_X1, QUEUE_Y1), (QUEUE_X2, QUEUE_Y2), (255, 0, 0), 2)
    cv2.putText(frame, "QUEUE ZONE", (QUEUE_X1, QUEUE_Y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)

    # Process Active Tracking Detections
    for i in range(len(detections)):
        x1, y1, x2, y2 = map(int, detections.xyxy[i])
        track_id = detections.tracker_id[i]

        if track_id is None:
            continue

        # Target center coordinates
        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)
        all_positions.append((center_x, center_y))

        # Check Queue Spatial Zone Inclusion
        if QUEUE_X1 <= center_x <= QUEUE_X2 and QUEUE_Y1 <= center_y <= QUEUE_Y2:
            queue_count += 1

        if track_id not in entry_times:
            entry_times[track_id] = datetime.now()

        cv2.circle(frame, (center_x, center_y), 5, (255, 0, 0), -1)

        # Vector Crossing Logic
        if track_id in last_positions:
            previous_y = last_positions[track_id]

            # Downward Tripwire Crossing -> Entry
            if previous_y < LINE_Y <= center_y and track_id not in counted_entry:
                entries += 1
                counted_entry.add(track_id)
                save_event(
                    person_id=track_id,
                    event_type="ENTRY",
                    timestamp=datetime.now(),
                    dwell_time=None
                )
                print(f"ENTRY -> {track_id}")

            # Upward Tripwire Crossing -> Exit
            elif previous_y > LINE_Y >= center_y and track_id not in counted_exit:
                exits += 1
                counted_exit.add(track_id)
                
                if track_id in entry_times:
                    dwell_time = (datetime.now() - entry_times[track_id]).total_seconds()
                    del entry_times[track_id]
                else:
                    dwell_time = 0.0

                save_event(
                    person_id=track_id,
                    event_type="EXIT",
                    timestamp=datetime.now(),
                    dwell_time=dwell_time
                )
                print(f"EXIT -> {track_id} | Dwell: {int(dwell_time)}s")

        last_positions[track_id] = center_y

        # Visual Annotations
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, f"ID:{track_id}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    # Calculate real-time metrics
    occupancy = entries - exits

    # --- CRITICAL FIX: Push live frame data to backend state ---
    store_state.entries = entries
    store_state.exits = exits
    store_state.occupancy = occupancy
    store_state.queue_count = queue_count

    # UI Metrics Panel (On-screen Display)
    metrics = [
        (f"Entries: {entries}", (0, 255, 0)),
        (f"Exits: {exits}", (0, 255, 0)),
        (f"Occupancy: {occupancy}", (0, 255, 0)),
        (f"Queue: {queue_count}", (255, 0, 0))
    ]
    
    for idx, (text, color) in enumerate(metrics):
        cv2.putText(frame, text, (20, 40 + (idx * 40)), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("Store Intelligence System", frame)
    if cv2.waitKey(1) == 27:  # ESC key breaks processing loop
        break

cap.release()
cv2.destroyAllWindows()

# --- Post-Processing: Blended Heatmap Generation ---
if len(all_positions) > 0 and last_frame is not None:
    heatmap = np.zeros((frame_height, frame_width), dtype=np.float32)
    pos_array = np.array(all_positions)
    xs, ys = pos_array[:, 0], pos_array[:, 1]
    
    valid_mask = (xs >= 20) & (xs < frame_width - 20) & (ys >= 20) & (ys < frame_height - 20)
    xs, ys = xs[valid_mask], ys[valid_mask]
    
    np.add.at(heatmap, (ys, xs), 1)
    heatmap = cv2.GaussianBlur(heatmap, (51, 51), 0)
    normalized = cv2.normalize(heatmap, None, 0, 255, cv2.NORM_MINMAX).astype("uint8")
    colored_heatmap = cv2.applyColorMap(normalized, cv2.COLORMAP_JET)
    overlay = cv2.addWeighted(last_frame, 0.6, colored_heatmap, 0.4, 0)

    cv2.imwrite("heatmap.png", overlay)
    print("Heatmap saved successfully as heatmap.png")