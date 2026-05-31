import cv2
import supervision as sv
from ultralytics import YOLO
from datetime import datetime

from event_store import save_event

VIDEO_PATH = "../data/store.mp4"

model = YOLO("yolov8n.pt")
tracker = sv.ByteTrack()

cap = cv2.VideoCapture(VIDEO_PATH)

entries = 0
exits = 0

last_positions = {}

counted_entry = set()
counted_exit = set()

entry_times = {}

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame_height = frame.shape[0]
    LINE_Y = frame_height // 2

    result = model(frame, verbose=False)[0]

    detections = sv.Detections.from_ultralytics(result)

    detections = detections[
        detections.class_id == 0
    ]

    detections = tracker.update_with_detections(
        detections
    )

    cv2.line(
        frame,
        (0, LINE_Y),
        (frame.shape[1], LINE_Y),
        (0, 0, 255),
        3
    )

    for i in range(len(detections)):

        x1, y1, x2, y2 = map(
            int,
            detections.xyxy[i]
        )

        track_id = detections.tracker_id[i]

        if track_id is None:
            continue

        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)

        if track_id not in entry_times:
            entry_times[track_id] = datetime.now()

        cv2.circle(
            frame,
            (center_x, center_y),
            5,
            (255, 0, 0),
            -1
        )

        if track_id in last_positions:

            previous_y = last_positions[
                track_id
            ]

            if (
                previous_y < LINE_Y
                and center_y >= LINE_Y
                and track_id not in counted_entry
            ):

                entries += 1

                counted_entry.add(track_id)

                save_event(
                    person_id=track_id,
                    event_type="ENTRY",
                    timestamp=datetime.now()
                )

                print(f"ENTRY -> {track_id}")

            elif (
                previous_y > LINE_Y
                and center_y <= LINE_Y
                and track_id not in counted_exit
            ):

                exits += 1

                counted_exit.add(track_id)

                dwell_time = (
                    datetime.now()
                    - entry_times[track_id]
                ).total_seconds()

                save_event(
                    person_id=track_id,
                    event_type="EXIT",
                    timestamp=datetime.now(),
                    dwell_time=dwell_time
                )

                print(
                    f"EXIT -> {track_id} | Dwell: {int(dwell_time)}s"
                )

        last_positions[
            track_id
        ] = center_y

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            f"ID:{track_id}",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    occupancy = entries - exits

    cv2.putText(
        frame,
        f"Entries: {entries}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Exits: {exits}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"Occupancy: {occupancy}",
        (20, 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow(
        "Store Intelligence System",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()