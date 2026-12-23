import cv2
import json, os, threading

class Camera:
    def __init__(self):
        os.makedirs("cam", exist_ok=True)
        if not os.path.exists("config/camera.json"):
            os.makedirs("config", exist_ok=True)#create the directory
            #write a default config
            def_config={
                "webcam_id":0,
                "easter":"egg"
            }
            with open("config/camera.json","w",encoding="utf-8") as f:
                json.dump(def_config, f)
                
        with open("config/camera.json", "r", encoding="utf-8") as f: #read the facetracking config
            self.config = json.load(f)
        self._stop_event = threading.Event()
        self._thread = None
    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._stop_event.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
    def stop(self):
        self._stop_event.set()
        if self._thread:
            self._thread.join()
    def _run(self):
        self.cap = cv2.VideoCapture(self.config["webcam_id"]) #open the webcam
        while not self._stop_event.is_set():
            if self.cap.isOpened():
                ok, frame = self.cap.read()
                if ok:
                    cv2.imwrite("cam/webcam_tmp.jpg",frame)
                    os.replace("cam/webcam_tmp.jpg","cam/webcam.jpg")
                if self.config["easter"]!="egg":
                    raise RuntimeError("I see you found the easter egg. This is not a bug")
            else:
                break
        self.cap.release()