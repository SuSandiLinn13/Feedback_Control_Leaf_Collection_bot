#!/usr/bin/env python3
import gi
import signal
from gi.repository import Gst, GstRtspServer, GLib

# 1. Initialize GStreamer and RTSP Server
gi.require_version('Gst', '1.0')
gi.require_version('GstRtspServer', '1.0')

Gst.init(None)

class CameraRtspServer:
    def __init__(self):
        # Create RTSP server
        self.server = GstRtspServer.RTSPServer.new()
        self.server.set_service("8554")  # Default RTSP port

        # Create mount points for endpoints (like /camera)
        mounts = self.server.get_mount_points()

        # Create a media factory
        factory = GstRtspServer.RTSPMediaFactory.new()

        # 2️⃣ Define pipeline for real camera
        # v4l2src = Linux webcam input
        # Use "device=/dev/video0" to select your camera
        pipeline_str = (
            "( v4l2src device=/dev/video0 ! "
            "video/x-raw,width=640,height=480,framerate=30/1 ! "
            "videoconvert ! "
            "x264enc tune=zerolatency bitrate=800 speed-preset=superfast ! "
            "rtph264pay name=pay0 pt=96 )"
        )

        # Assign the pipeline
        factory.set_launch(pipeline_str)

        # Allow multiple clients to view the same stream
        factory.set_shared(True)

        # Mount this stream at /camera
        mounts.add_factory("/camera", factory)

        # Attach the server to the default main context
        self.server.attach(None)

        # Print stream URL
        print("\n📷 RTSP Camera Server started at:")
        print("   rtsp://127.0.0.1:8554/camera")

        # Setup main loop
        self.loop = GLib.MainLoop()
        signal.signal(signal.SIGINT, self.shutdown)

    def run(self):
        self.loop.run()

    def shutdown(self, sig, frame):
        print("\n Shutting down...")
        self.loop.quit()


if __name__ == "__main__":
    server = CameraRtspServer()
    server.run()
