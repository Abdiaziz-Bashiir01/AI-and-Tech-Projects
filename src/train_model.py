from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score
import pickle

def main():
    # Locate files relative to this script
    base = Path(__file__).resolve().parent.parent
    data_path = base / 'data' / 'movie_reviews.csv'
    model_path = base / 'models' / 'sentiment_model.pkl'

    print(f"Loading data from {data_path}")
    data = pd.read_csv(data_path)
    # Ensure text column is string
    X = data['text'].astype(str)
    y = data['label'].astype(str)

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Vectorize
    vectorizer = TfidfVectorizer(stop_words='english', max_df=0.95, min_df=1)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # Train
    model = MultinomialNB()
    model.fit(X_train_vec, y_train)

    # Evaluate
    y_pred = model.predict(X_test_vec)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

    # Save model + vectorizer
    model_path.parent.mkdir(parents=True, exist_ok=True)
    with open(model_path, 'wb') as f:
        pickle.dump({'model': model, 'vectorizer': vectorizer}, f)
    print(f"Saved model and vectorizer to {model_path}")

if __name__ == '__main__':
    main()
