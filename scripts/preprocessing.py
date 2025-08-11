import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# Load the dataset
file_path = "../data/raw_data.csv"
data = pd.read_csv(file_path)

# Display first 5 rows to inspect
print(data.head())

# Check for missing values
print("Missing values before handling:\n", data.isnull().sum())

# Fill missing numerical values with mean
data.fillna(data.mean(numeric_only=True), inplace=True)

# Verify no missing values remain
print("\nMissing values after handling:\n", data.isnull().sum())

# Label encoding for species column
label_encoder = LabelEncoder()
data['species_encoded'] = label_encoder.fit_transform(data['species'])

print(data.head())

# Features (X) and Target (y)
X = data.drop('species', axis=1)
y = data['species']

# Split into 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)

# Save processed data
X_train.to_csv("../processed_data/X_train.csv", index=False)
X_test.to_csv("../processed_data/X_test.csv", index=False)
y_train.to_csv("../processed_data/y_train.csv", index=False)
y_test.to_csv("../processed_data/y_test.csv", index=False)

print("Data preprocessing completed and saved!")