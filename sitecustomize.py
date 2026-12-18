import types
import cv2
import numpy as np

try:
    import mediapipe as mp
    if not hasattr(mp, "solutions"):
        class _FakeRelativeBoundingBox:
            def __init__(self, xmin, ymin, width, height):
                self.xmin = xmin
                self.ymin = ymin
                self.width = width
                self.height = height

        class _FakeLocationData:
            def __init__(self, bbox):
                self.relative_bounding_box = bbox

        class _FakeDetection:
            def __init__(self, bbox):
                self.location_data = _FakeLocationData(bbox)
                self.score = [0.9]

        class _FakeDetectionResult:
            def __init__(self, detections):
                self.detections = detections

        class _FakeFaceDetection:
            def __init__(self, *args, **kwargs):
                self._cascade = cv2.CascadeClassifier(
                    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
                )

            def process(self, image_rgb):
                if image_rgb is None:
                    return _FakeDetectionResult([])
                h, w = image_rgb.shape[:2]
                gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
                faces = self._cascade.detectMultiScale(gray, 1.1, 4)
                detections = []
                for (x, y, fw, fh) in faces:
                    bbox = _FakeRelativeBoundingBox(x / w, y / h, fw / w, fh / h)
                    detections.append(_FakeDetection(bbox))
                return _FakeDetectionResult(detections)

            def close(self):
                pass

            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        class _FakeSegResult:
            def __init__(self, mask):
                self.segmentation_mask = mask

        class _FakeSelfieSegmentation:
            def __init__(self, *args, **kwargs):
                pass

            def process(self, image_rgb):
                if image_rgb is None:
                    return _FakeSegResult(None)
                h, w = image_rgb.shape[:2]
                return _FakeSegResult(np.ones((h, w), dtype=np.float32))

            def close(self):
                pass

            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        face_detection_mod = types.SimpleNamespace(FaceDetection=_FakeFaceDetection)
        selfie_seg_mod = types.SimpleNamespace(SelfieSegmentation=_FakeSelfieSegmentation)
        drawing_mod = types.SimpleNamespace(draw_detection=lambda *a, **k: None)

        mp.solutions = types.SimpleNamespace(
            face_detection=face_detection_mod,
            selfie_segmentation=selfie_seg_mod,
            drawing_utils=drawing_mod,
        )
except Exception:
    pass