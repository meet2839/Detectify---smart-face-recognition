import cv2
import streamlit as st
import time
import os

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def face_app():
    st.subheader("📸 Face Detection & Capture")

    run = st.checkbox("Start Camera")
    capture_photo = st.button("Capture Photo")
    record_video = st.button("Record Video")

    FRAME_WINDOW = st.image([])

    camera = cv2.VideoCapture(0)

    # Video recording setup
    video_writer = None
    recording = False

    if not os.path.exists("opencv2/Projects/saved_photos"):
        os.makedirs("opencv2/Projects/saved_photos")

    if not os.path.exists("opencv2/Projects/saved_videos"):
        os.makedirs("opencv2/Projects/saved_videos")

    while run:
        ret, frame = camera.read()

        if not ret:
            st.error("Camera not found!")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        # Draw face bounding boxes
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

        FRAME_WINDOW.image(frame, channels="BGR")

        # Capture photo
        if capture_photo:
            filename = f"opencv2/Projects/saved_photos/photo_{int(time.time())}.jpg"
            cv2.imwrite(filename, frame)
            st.success(f"Photo saved: {filename}")
            capture_photo = False

        # Record video
        if record_video and not recording:
            fourcc = cv2.VideoWriter_fourcc(*"mp4v")
            filename = f"opencv2/Projects/saved_videos/video_{int(time.time())}.mp4"
            video_writer = cv2.VideoWriter(filename, fourcc, 20.0, (frame.shape[1], frame.shape[0]))
            recording = True
            st.success("Recording started...")

        if recording:
            video_writer.write(frame)

        # Stop recording when user unchecks camera
        if not run and recording:
            video_writer.release()
            st.success(f"Video saved successfully!")
            recording = False

    camera.release()