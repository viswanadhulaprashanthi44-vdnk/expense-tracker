
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

st.set_page_config(page_title="HirePath AI", layout="wide")

st.title("🚀 HirePath AI - Job Skill Matching Platform")

# -----------------------------
# SAMPLE DATASET (You can replace with real data)
# -----------------------------
np.random.seed(42)

n_samples = 200

data = pd.DataFrame({
    "Python": np.random.randint(0, 10, n_samples),
    "Java": np.random.randint(0, 10, n_samples),
    "SQL": np.random.randint(0, 10, n_samples),
    "DSA": np.random.randint(0, 10, n_samples),
    "Communication": np.random.randint(0, 10, n_samples),
})

# Target: Job Ready (1) or Not (0)
data["JobReady"] = (data.sum(axis=1) > 25).astype(int)

# -----------------------------
# SIDEBAR INPUT
# -----------------------------
st.sidebar.header("Enter Your Skill Levels (0-10)")
python = st.sidebar.slider("Python", 0, 10, 5)
java = st.sidebar.slider("Java", 0, 10, 5)
sql = st.sidebar.slider("SQL", 0, 10, 5)
dsa = st.sidebar.slider("DSA", 0, 10, 5)
comm = st.sidebar.slider("Communication", 0, 10, 5)

user_input = np.array([[python, java, sql, dsa, comm]])

# -----------------------------
# EDA SECTION
# -----------------------------
st.subheader("📊 Exploratory Data Analysis (EDA)")

st.write("Dataset Preview:")
st.dataframe(data.head())

fig, ax = plt.subplots()
data.drop("JobReady", axis=1).mean().plot(kind="bar", ax=ax)
st.pyplot(fig)

# -----------------------------
# MODEL TRAINING
# -----------------------------
X = data.drop("JobReady", axis=1)
y = data["JobReady"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Random Forest
rf_model = RandomForestClassifier()
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)

# SVM
svm_model = SVC()
svm_model.fit(X_train, y_train)
svm_pred = svm_model.predict(X_test)

# -----------------------------
# MODEL PERFORMANCE
# -----------------------------
st.subheader("🤖 Model Performance")

st.write("Random Forest Accuracy:", accuracy_score(y_test, rf_pred))
st.write("SVM Accuracy:", accuracy_score(y_test, svm_pred))

# -----------------------------
# USER PREDICTION
# -----------------------------
st.subheader("🎯 Your Career Prediction")

rf_user = rf_model.predict(user_input)[0]

if rf_user == 1:
    st.success("✅ You are Job Ready!")
else:
    st.error("❌ You need to improve your skills.")

# -----------------------------
# SKILL GAP ANALYSIS
# -----------------------------
st.subheader("📉 Skill Gap Analysis")

skills = ["Python", "Java", "SQL", "DSA", "Communication"]
values = [python, java, sql, dsa, comm]

skill_df = pd.DataFrame({"Skill": skills, "Score": values})

st.bar_chart(skill_df.set_index("Skill"))

low_skills = skill_df[skill_df["Score"] < 5]

if not low_skills.empty:
    st.warning("⚠️ Improve these skills:")
    st.write(low_skills)
else:
    st.success("🎉 Great! All skills are strong.")

# -----------------------------
# JOB RECOMMENDATION (RULE-BASED)
# -----------------------------
st.subheader("💼 Job Recommendations")

if python > 7 and dsa > 7:
    st.write("👉 Software Developer")
elif sql > 7:
    st.write("👉 Data Analyst")
elif comm > 8:
    st.write("👉 HR / Management Roles")
else:
    st.write("👉 Explore internships and skill-building roles")

# -----------------------------
# FOOTER
# -----------------------------
st.write("---")
st.write("Built with ❤️ using Streamlit, ML & EDA")
