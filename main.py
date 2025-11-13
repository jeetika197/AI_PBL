import cv2
import os

video_path = os.path.join("chapter5-running yolo", "videos", "cycles.mp4")

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("❌ Could not open video. Check path or file is corrupted.")
else:
    print("✅ Video loaded successfully")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Video Test", frame)

        if cv2.waitKey(1) & 0xFF == 27:  # ESC to quit
            break

cap.release()
cv2.destroyAllWindows()
