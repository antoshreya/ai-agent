import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# For text processing
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# For model building
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

print("Libraries imported successfully!")
try:
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
    nltk.data.find('corpora/omw-1.4')
    print("NLTK data already downloaded.")
except LookupError: # Corrected exception handling
    print("Downloading NLTK data...")
    nltk.download('stopwords')
    nltk.download('wordnet')
    nltk.download('omw-1.4') # Open Multilingual Wordnet for lemmatizer
    print("NLTK data downloaded successfully!")
df = pd.read_excel('/content/customer_support_tickets.xlsx')

print("Dataset loaded successfully!")
display(df.head())
nitialize the WordNet Lemmatizer
lemmatizer = WordNetLemmatizer()

# Get English stopwords
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove punctuation and numbers
    text = re.sub(r'[^a-z]', ' ', text)
    # Tokenize
    words = text.split()
    # Remove stopwords and lemmatize
    words = [lemmatizer.lemmatize(word) for word in words if word not in stop_words]
    # Join back to string
    return ' '.join(words)

# Apply preprocessing to the 'Ticket Description' column
df['cleaned_description'] = df['Ticket Description'].apply(preprocess_text)

print("Text preprocessing complete!")
display(df[['Ticket Description', 'cleaned_description']].head())

df['cleaned_description'] = df['Ticket Description'].apply(preprocess_text)

print("Text preprocessing complete!")
display(df[['Ticket Description', 'cleaned_description']].head())
 Initialize TF-IDF Vectorizer
tfidf_vectorizer = TfidfVectorizer(max_features=5000) # Limiting to top 5000 features for efficiency

# Fit and transform the cleaned descriptions
X = tfidf_vectorizer.fit_transform(df['cleaned_description'])
y = df['Ticket Type'] # Assuming 'Ticket Type' is the target column

print("TF-IDF vectorization complete!")
print(f"Shape of feature matrix X: {X.shape}")
print(f"Shape of target vector y: {y.shape}")
 Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"X_train shape: {X_train.shape}")
print(f"X_test shape: {X_test.shape}")
print(f"y_train shape: {y_train.shape}")
print(f"y_test shape: {y_test.shape}")

# Initialize and train the Multinomial Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train, y_train)

print("Model training complete!")
print("MLP Classifier Performance:")
print("Accuracy:", accuracy_score(y_test, y_pred_mlp))
print("\nClassification Report:\n", classification_report(y_test, y_pred_mlp))

# Confusion Matrix
cm_mlp = confusion_matrix(y_test, y_pred_mlp)
print("\nConfusion Matrix:\n", cm_mlp)

# Plotting the confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(cm_mlp, annot=True, fmt='d', cmap='Blues', xticklabels=mlp_model.classes_, yticklabels=mlp_model.classes_)
plt.title('Confusion Matrix for MLP Classifier')
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.show()

# Store the accuracy for comparison
# (Assuming 'accuracies' dictionary is available from previous steps)
if 'accuracies' not in locals():
    accuracies = {}
accuracies['MLP'] = accuracy_score(y_test, y_pred_mlp)
print(f"\nMLP Accuracy stored: {accuracies['MLP']}")
user_input_ticket = input("Please enter a new customer support ticket description: ")
predicted_category = predict_ticket_type(user_input_ticket)
print(f"Predicted Ticket Type: {predicted_category}")

