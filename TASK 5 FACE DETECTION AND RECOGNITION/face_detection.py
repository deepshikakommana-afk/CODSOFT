import cv2

# =========================
# LOAD FACE DETECTOR
# =========================

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# =========================
# START WEBCAM
# =========================

video = cv2.VideoCapture(0)

print("===================================")
print(" ADVANCED FACE DETECTION SYSTEM ")
print("===================================")

# =========================
# MAIN LOOP
# =========================

while True:

    success, frame = video.read()

    if not success:
        break

    # Convert frame to grayscale
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # =========================
    # DRAW RECTANGLES
    # =========================

    for (x, y, w, h) in faces:

        # Face rectangle
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            3
        )

        # Text label
        cv2.putText(
            frame,
            "Face Detected",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # =========================
    # SHOW WEBCAM
    # =========================

    cv2.imshow(
        "Advanced Face Detection System",
        frame
    )

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# =========================
# CLOSE EVERYTHING
# =========================

video.release()

cv2.destroyAllWindows()