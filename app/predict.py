from pathlib import Path
import joblib
from sklearn.datasets import load_iris

MODEL_PATH = Path(__file__).parent.parent / "model.joblib"

model = joblib.load(MODEL_PATH)

SPECIES_NAMES = load_iris().target_names


def predict(features):
    prediction = model.predict([features])

    return SPECIES_NAMES[prediction[0]]