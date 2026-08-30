# Face detection using Haar Cascades

import cv2

face_cascade = cv2.CascadeClassifier(r"face detection code practice\haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier(r"face detection code practice\haarcascade_smile.xml")
eye_cascade = cv2.CascadeClassifier(r"face detection code practice\haarcascade_eye.xml")

camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    if not success:
        print("Couldnt read webcam")
        break

    grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(grey, 1.1, 12)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255,255,255), 2)

        region_of_interest_grey = grey[y:y+h, x:x+w]
        region_of_interest_color = frame[y:y+h, x:x+w]

        eyes = eye_cascade.detectMultiScale(region_of_interest_grey, 1.1, 8)

        if len(eyes) > 0:
            cv2.putText(frame, "Eyes Detected", (x, y-30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 1)

        smiles = smile_cascade.detectMultiScale(region_of_interest_grey, 1.6, 22)
        if len(smiles) > 0:
            cv2.putText(frame, "Smiling", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 1)

    cv2.imshow("Smart Face Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quitting")
        break

camera.release()
cv2.destroyAllWindows()