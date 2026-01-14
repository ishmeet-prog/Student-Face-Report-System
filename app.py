from flask import Flask, render_template, Response
import cv2

# Initialize the Flask 'Framework'
app = Flask(__name__)

# This function is the 'Logic' for the camera
def generate_frames():
    camera = cv2.VideoCapture(0)
    while True:
        # Capture frame-by-frame
        success, frame = camera.read()
        if not success:
            break
        else:
            # We must encode the image to show it on a website
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            # This is a special 'yield' statement for streaming video
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# This is a 'Route'. It tells Flask: 
# "When someone visits the home page (/), run this function."
@app.route('/')
def index():
    return "<h1>Student Detection System is Running!</h1>"

# This Route will actually stream the video
@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == "__main__":
    # Start the local server
    app.run(debug=True)