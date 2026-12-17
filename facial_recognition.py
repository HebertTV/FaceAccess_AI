from deepface import DeepFace
from pathlib import Path

MODEL_NAME = "Facenet512"
DETECTOR_BACKEND = "opencv"
DISTANCE_METRIC = "cosine"


def validate_image(image_path):

    path = Path(image_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"No se encontró la imagen: {image_path}"
        )

    faces = DeepFace.extract_faces(
        img_path=str(path),
        detector_backend=DETECTOR_BACKEND,
        enforce_detection=True
    )

    if len(faces) != 1:
        raise ValueError(
            "La imagen debe contener exactamente un rostro."
        )

    return str(path.resolve())


def verify_face(reference_image, captured_image):

    reference_image = validate_image(reference_image)
    captured_image = validate_image(captured_image)

    result = DeepFace.verify(
        img1_path=reference_image,
        img2_path=captured_image,
        model_name=MODEL_NAME,
        detector_backend=DETECTOR_BACKEND,
        distance_metric=DISTANCE_METRIC,
        enforce_detection=True
    )

    return {
        "verified": bool(result["verified"]),
        "distance": float(result["distance"]),
        "threshold": float(result["threshold"])
    }