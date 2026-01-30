import joblib

from app.consts import MODEL_PATH

if __name__ == '__main__':
    model = joblib.load(MODEL_PATH)
    print(model.predict([[1]]))

