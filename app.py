import streamlit as st
import mediapipe as mp
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pydub import AudioSegment
from moviepy.editor import VideoFileClip

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

st.title("AI Combo Card Generator")

with st.sidebar:
    input_type = st.selectbox("Select Input Type", ["Webcam", "Upload"])

if input_type == "Webcam":
    cap = cv2.VideoCapture(0)
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = mp_hands.process(rgb_frame)
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
        cv2.imshow('Frame', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

else:
    uploaded_file = st.file_uploader("Choose a file")
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded Image', width=400)

hand_type = st.selectbox("Select Hand Type", ["Right", "Left"])

combo_name = st.text_input("Enter Combo Name")

if st.button("Generate Combo Card"):
    narration = "This is the narration for the combo card"
    st.write("Narration: ", narration)

    scene_image = Image.new('RGB', (400, 400), color = (73, 109, 137))
    draw = ImageDraw.Draw(scene_image)
    font = ImageFont.load_default()
    draw.text((10, 10), combo_name, font=font, fill=(255, 255, 0))
    st.image(scene_image)

    final_card = Image.new('RGB', (800, 600), color = (73, 109, 137))
    left_panel = Image.new('RGB', (400, 600), color = (255, 255, 255))
    right_panel = Image.new('RGB', (400, 600), color = (255, 255, 255))
    left_panel.paste(image, (10, 10))
    right_panel.paste(scene_image, (10, 10))
    final_card.paste(left_panel, (0, 0))
    final_card.paste(right_panel, (400, 0))
    st.image(final_card)
