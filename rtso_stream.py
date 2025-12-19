from flask import Flask, Response
import cv2
import time

app = Flask(__name__)

# Initialize the webcam capture. 0 typically refers to the built-in webcam.
# You might need to change this number (e.g., 1, 2) for an external USB camera.
camera = cv2.VideoCapture(2)
time.sleep(1) # Give the camera time to initialize

def generate_frames():
    """
    Generator function that streams frames from the webcam.
    It yields each frame as an MJPEG part with a boundary marker.
    """
    if not camera.isOpened():
        print("🔴 Error: Could not open camera.")
        return

    while True:
        # Read a frame from the camera
        success, frame = camera.read()
        
        if not success:
            print("⚠️ Frame read failed, attempting to continue...")
            break
        
        # Encode the frame as JPEG
        # We use a JPEG format because it's a common image compression 
        # that allows for quick streaming over HTTP.
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        # The 'yield' sends the frame to the client as part of the stream
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/video_feed')
def video_feed():
    """
    The main route that serves the video stream.
    It sets the correct 'multipart/x-mixed-replace' content type for MJPEG streaming.
    """
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def index():
    """
    A simple HTML page to embed and view the video feed.
    """
    return (
        "<html>"
        "<head><title>Webcam Stream</title></head>"
        "<body>"
        "<h1>Live Python Webcam Feed</h1>"
        # The <img> tag's src points to the video_feed route
        '<img src="/video_feed" width="640" height="480">'
        "</body>"
        "</html>"
    )

if __name__ == '__main__':
    # Running on 0.0.0.0 makes the server accessible from other devices 
    # on your local network. The default port is 5000.
    print("Server running at http://<Your_IP_Address>:5000/")
    app.run(host='0.0.0.0', port='5000')