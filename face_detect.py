import cv2

img = cv2.imread('input.jpg')

if img is None:
    print("Error: Could not open input.jpg")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

print(f"Number of faces detected: {len(faces)}")

for (x, y, w, h) in faces:
    color_green = (0, 255, 0)
    cv2.rectangle(img, (x, y), (x + w, y + h), color_green, thickness=3)
    
    cv2.putText(img, "Face Detected", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_green, 2)

cv2.imwrite('output_faces.jpg', img)

window_name = 'Face Detection Result'
cv2.imshow(window_name, img)

print("Press any key or close the window to exit.")
while True:
    if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
        break
    if cv2.waitKey(1) & 0xFF != 255:
        break

cv2.destroyAllWindows()
print("Finished!")