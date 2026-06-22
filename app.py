import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# -------------------------
# Page Configuration
# -------------------------

st.set_page_config(
    page_title="Iris Flower Classifier",
    page_icon="🌸",
    layout="centered"
)

# -------------------------
# Load Dataset
# -------------------------

df = pd.read_csv("Iris.csv")

if "Id" in df.columns:
    df = df.drop("Id", axis=1)

# -------------------------
# Features and Target
# -------------------------

X = df.drop("Species", axis=1)
y = df["Species"]

# -------------------------
# Train Model
# -------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Accuracy

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# -------------------------
# UI
# -------------------------

st.title("🌸 Iris Flower Classification")

st.write(
    """
    Predict the species of an Iris flower using Machine Learning.
    Enter the flower measurements below.
    """
)

st.success(f"Model Accuracy: {accuracy*100:.2f}%")

st.divider()

# Input Section

sepal_length = st.slider(
    "Sepal Length (cm)",
    min_value=4.0,
    max_value=8.0,
    value=5.1
)

sepal_width = st.slider(
    "Sepal Width (cm)",
    min_value=2.0,
    max_value=5.0,
    value=3.5
)

petal_length = st.slider(
    "Petal Length (cm)",
    min_value=1.0,
    max_value=7.0,
    value=1.4
)

petal_width = st.slider(
    "Petal Width (cm)",
    min_value=0.1,
    max_value=3.0,
    value=0.2
)

# -------------------------
# Prediction
# -------------------------

if st.button("Predict Species"):

    sample = pd.DataFrame(
        [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]],
        columns=X.columns
    )

    prediction = model.predict(sample)[0]

    st.subheader("Prediction Result")

    if prediction == "Iris-setosa":
        st.success("🌼 Species: Iris Setosa")

    elif prediction == "Iris-versicolor":
        st.success("🌺 Species: Iris Versicolor")

    elif prediction == "Iris-virginica":
        st.success("🌸 Species: Iris Virginica")

    else:
        st.success(f"Species: {prediction}")

    st.write("Input Values")

    st.dataframe(sample)