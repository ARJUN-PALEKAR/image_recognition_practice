# import cv2

# face_cascade = cv2.CascadeClassifier(r"face detection code practice\haarcascade_frontalface_default.xml")

# camera = cv2.VideoCapture(0)

# while True:
#     success, frame = camera.read()

#     # Were doing gray scale conversion so that our speed and accuracy is maximized and detection works best in gray scale
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#     faces = face_cascade.detectMultiScale(gray, 1.3, 12)# face is a variable and face_cascade is the pre trained model called to detect multi scale


#     for (x,y,w,h) in faces:
#         cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 255, 255), 2)


#         # x,y top left corner of rectangle and its the distance from left, distance from top
#         # x+w, y+h here w and h are the width and height of the face so we get the bottom right corner of the rectangle and hence those points are required in the cv2.rectangle() syntax


#     cv2.imshow("Webcam Face Detection", frame)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         print("Quitting")
#         break

# camera.release()
# cv2.destroyAllWindows()




import cv2
face_cascade = cv2.CascadeClassifier(r"face detection code practice\haarcascade_frontalface_default.xml")
camera = cv2.VideoCapture(0)

while True:
    success, frames = camera.read()

    if not success:
        print("Couldnt read cam feed")
        break

    grey = cv2.cvtColor(frames, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(grey, 1.4, 15)

    for x,y,w,h in faces:
        cv2.rectangle(frames, (x,y), (x+w, y+h), (255,255,255), 1)

    cv2.imshow("Webcam Feed", frames)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quitting")
        break

camera.release()
cv2.destroyAllWindows()