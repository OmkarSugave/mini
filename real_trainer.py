# real_trainer.py

from dataset import load_dataset, preprocess
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


def train_real_model():
    """
    Train model on real dataset
    """

    df = load_dataset()
    X, y = preprocess(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    acc = accuracy_score(y_test, preds)

    return model, acc, y_test, preds


# -----------------------------------
# 🔥 NEW: PREDICTION FUNCTION (HYBRID MODEL)
# -----------------------------------

def predict_career(model, user_features):
    """
    Returns probability for each career
    """

    probs = model.predict_proba([user_features])[0]
    classes = model.classes_

    return dict(zip(classes, probs))


# -----------------------------------
# 🔥 OPTIONAL: GET TOP CAREER
# -----------------------------------

def get_best_career(prob_dict):
    """
    Returns best career based on probability
    """
    return max(prob_dict, key=prob_dict.get)