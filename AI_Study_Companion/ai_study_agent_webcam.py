import streamlit as st
import cv2
import numpy as np
import pyttsx3

# Initialize text-to-speech
engine = pyttsx3.init()

# Load Haarcascade classifiers
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
smile_cascade = cv2.CascadeClassifier('haarcascade_smile.xml')

# Streamlit UI
st.title("AI Study Companion")
st.write("Welcome! Your AI agent is ready to run.")

# Input topic
topic = st.text_input("Enter topic to study:")

if topic:
    tips = [
        f"Tip 1: Make a mind map for {topic}.",
        f"Tip 2: Practice questions on {topic} daily.",
        f"Tip 3: Take short breaks while studying {topic}."
    ]
    for tip in tips:
        st.write(tip)
        engine.say(tip)
    engine.runAndWait()

# Webcam Snapshot using Streamlit
st.subheader("Webcam Snapshot")
img_file_buffer = st.camera_input("Take a selfie")

if img_file_buffer:
    # Convert to OpenCV image
    file_bytes = np.asarray(bytearray(img_file_buffer.read()), dtype=np.uint8)
    image_cv = cv2.imdecode(file_bytes, 1)
    gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
    mood_message = "Could not detect face!"

    for (x, y, w, h) in faces:
        cv2.rectangle(image_cv, (x, y), (x+w, y+h), (255,0,0), 2)
        roi_gray = gray[y:y+h, x:x+w]

        # Detect smiles
        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.3,
            minNeighbors=10,
            minSize=(25, 25)
        )
        for (sx, sy, sw, sh) in smiles:
            cv2.rectangle(image_cv, (x+sx, y+sy), (x+sx+sw, y+sy+sh), (0,255,0), 2)

        mood_message = "You look happy! Keep going with your studies." if len(smiles) > 0 else "You look neutral or serious. Focus and study well!"

    # Show result
    st.image(cv2.cvtColor(image_cv, cv2.COLOR_BGR2RGB), caption="Face + Smile Detection")
    st.write(mood_message)
    engine.say(mood_message)
    engine.runAndWait()
