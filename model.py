import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import MultiLabelBinarizer, LabelEncoder

# Load the updated dataset with proper encoding
try:
    df = pd.read_csv("updated_disease_dataset.csv", encoding='latin1')
except Exception as e:
    print("❌ Error reading CSV file:", e)
    exit()

# Fill missing values in symptom columns with empty strings
for col in ["Symptom1", "Symptom2", "Symptom3", "Symptom4"]:
    if col in df.columns:
        df[col] = df[col].fillna("")
    else:
        print(f"❌ Missing column: {col}")
        exit()

# Combine symptoms into a list
df["Symptoms"] = df[["Symptom1", "Symptom2", "Symptom3", "Symptom4"]].values.tolist()

# Encode symptoms using MultiLabelBinarizer
mlb = MultiLabelBinarizer()
X = mlb.fit_transform(df["Symptoms"])

# Encode disease names using LabelEncoder
le = LabelEncoder()
y = le.fit_transform(df["Disease"])

# Train a Random Forest C