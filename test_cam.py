import cv2

# This opens your webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    # This displays the live feed in a window
    cv2.imshow('Testing Camera - Press Q to Quit', frame)
    
    # If you press 'q', the window closes
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()