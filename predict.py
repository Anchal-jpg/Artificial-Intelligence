#First import text preprocessing
#liabraries
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
#Second import sklearn dep
import joblib


import string
# punctuation=string.punctuation
def preprocess_text(text_list):
    cleaned = []
    english_stopwords = stopwords.words('english')
    stem = PorterStemmer()
    wnet = WordNetLemmatizer()
    punct = string.punctuation

    for text in text_list:   #list ke har sentence par kaam
        text = text.lower()
        token_words = word_tokenize(text)

        punctuation_filter = [word for word in token_words if word not in punct]
        filtered_token = [word for word in punctuation_filter if word not in english_stopwords]

        lemmatized_words = []
        for word in filtered_token:
            lemmatized_words.append(wnet.lemmatize(word, "v"))

        cleaned_text = " ".join(lemmatized_words)
        cleaned.append(cleaned_text)

    return cleaned

def predict_intent(user_input):
  vectorizer=joblib.load("tfidf.pkl")
  logistic=joblib.load("intent_clf_model.pkl")
  user_input="hola"
  processed=preprocess_text([user_input])
  used_vector=vectorizer.transform(processed)
  prediction=logistic.predict(used_vector)
  # print(prediction)
  return prediction[0]
