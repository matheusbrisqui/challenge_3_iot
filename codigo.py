import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

cap = cv2.VideoCapture(0)

scale_factor = 1.1
min_neighbors = 5
margin = 40

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, scaleFactor=scale_factor, minNeighbors=min_neighbors, minSize=(30, 30))

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        x_min = max(0, x - margin)
        y_min = max(0, y - margin)
        x_max = min(frame.shape[1], x + w + margin)
        y_max = min(frame.shape[0], y + h + margin)

        cv2.rectangle(frame, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)

    if results.multi_face_landmarks:
        for landmarks in results.multi_face_landmarks:
            landmarks_to_show = [33, 133, 362, 263, 61, 291, 199]

            for idx in landmarks_to_show:
                x_landmark, y_landmark = int(landmarks.landmark[idx].x * frame.shape[1]), int(landmarks.landmark[idx].y * frame.shape[0])
                cv2.circle(frame, (x_landmark, y_landmark), 3, (0, 0, 255), -1)

    cv2.putText(frame, f"scaleFactor: {scale_factor}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.putText(frame, f"minNeighbors: {min_neighbors}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imshow('Detecção Facial com Landmarks e Ajuste de Retângulo', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('i'):
        scale_factor += 0.1  # Aumentar o scaleFactor
    if key == ord('d'):
        scale_factor -= 0.1  # Diminuir o scaleFactor
    if key == ord('w'):
        min_neighbors += 1  # Aumentar minNeighbors
    if key == ord('s'):
        min_neighbors -= 1  # Diminuir minNeighbors
    if key == ord('q'):
        break  # Fechar quando pressionar 'q'

cap.release()
cv2.destroyAllWindows()