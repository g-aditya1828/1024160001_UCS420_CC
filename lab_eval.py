#ques 1
reviews = ["the mobile camera is excellent","the mobile battery is poor","the camera quality is excellent"]

#a
reviews = [review.lower() for review in reviews]
from nltk.tokenize import word_tokenize
tokens = word_tokenize(reviews)

#b
from nltk.corpus import stopwords
stop_words = set(stopwords.words('english'))
filtered_reviews = [[word for word in review if word not in stop_words] for review in reviews]
print(filtered_reviews)

#c
from nltk.stem import regexpStemmer
res = regexpStemmer.RegexpStemmer(r'ing$|s$|e$|able$')
stemmed_reviews = [[res.stem(word) for word in review] for review in filtered_reviews]
print(stemmed_reviews)

#d
from sklearn.feature_extraction.text import CountVectorizer
vectorizer = CountVectorizer()
text = vectorizer.fit_transform(stemmed_reviews)
print(text.toarray())

#e
print(vectorizer.get_feature_names_out())
# mobile , camera , battery , poor , quality , excellent
#mobile , camera
