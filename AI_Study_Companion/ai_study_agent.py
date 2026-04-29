import cv2
import streamlit as st
import pyttsx3
import numpy as np

# Initialize text-to-speech
engine = pyttsx3.init()

# Load Haarcascade classifiers
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier('haarcascade_smile.xml')

# Streamlit interface
st.title("AI Study Companion")
st.write("Welcome! Your AI agent is ready to run.")

# Input topic
topic = st.text_input("Enter topic to study:")

if topic:
    # Example study tips
    tips = [
        f"Tip 1: Make a mind map for {topic}.",
        f"Tip 2: Practice questions on {topic} daily.",
        f"Tip 3: Take short breaks while studying {topic}."
    ]
    for tip in tips:
        st.write(tip)
        engine.say(tip)
    engine.runAndWait()

# Webcam Snapshot
st.subheader("Webcam Snapshot")
if st.button("Take a selfie"):
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()
    if ret:
        image_cv = frame.copy()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
        mood_message = "Could not detect face!"

        for (x, y, w, h) in faces:
            # Draw rectangle around face
            cv2.rectangle(image_cv, (x, y), (x+w, y+h), (255,0,0), 2)

            roi_gray = gray[y:y+h, x:x+w]
