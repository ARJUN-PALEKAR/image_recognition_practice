import cv2

camera = cv2.VideoCapture(0)

choice = int(input(" 1. Show live feed\n 2. Record a video\n 3. Exit\n Your Choice : "))

if choice == 1:
    while True:
        success, frame = camera.read()

        if not success:
            print("Error loading cam feed")
            break

        cv2.imshow("Live Feed", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Quitting")
            break
    camera.release()
    cv2.destroyAllWindows()


elif choice == 2:
    name = input("Enter the filename : ")
    if not name.endswith('.mp4'):
        name += '.mp4'
    frame_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
    codec = cv2.VideoWriter_fourcc(*'XVID')
    recorder = cv2.VideoWriter(name, codec, 30, (frame_width, frame_height))
                       
    while True:
        success, frame = camera.read()

        if not success:
            print("Error loading feed cam")
            break

        recorder.write(frame)
        cv2.imshow("Recording Feed", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Quitting")
            break

    camera.release()
    recorder.release()
    cv2.destroyAllWindows()

else:
    print("Quitting Directly")