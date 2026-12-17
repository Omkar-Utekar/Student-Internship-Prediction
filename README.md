# 🎓 CampusHire AI – Student Placement Prediction

**An AI-powered Student Placement Prediction and Career Readiness Portal built using Machine Learning and Streamlit.**

CampusHire AI is an interactive machine learning web application designed to help students evaluate their placement readiness, identify skill gaps, and understand how improvements in academic performance, internship experience, communication skills, and projects can influence their placement probability.

The platform also provides administrators with tools for bulk student prediction, model insights, and student account management.

---

## 🚀 Key Features

### 👨‍🎓 Student Features

- **Student Authentication:** Secure login and student registration with role-based access.
- **Placement Prediction:** Predicts placement probability using a trained Logistic Regression model.
- **Skill Gap Simulator:** Simulates improvements in CGPA, communication skills, internship experience, and completed projects.
- **Personalized Action Plan:** Identifies potential improvements that can help students reach the model's placement threshold.
- **Prediction History:** Stores previous predictions and provides individual career reports.
- **Profile Management:** Update personal information, contact details, profile pictures, and passwords.
- **Reviews & Ratings:** Submit feedback and view reviews from other students.

### 🛠️ Admin Features

- **Batch CSV Prediction:** Upload multiple student records and generate placement predictions in bulk.
- **Analytics Dashboard:** Analyze prediction trends and student placement statistics.
- **Model Insights:** Explore Logistic Regression feature coefficients and the decision threshold.
- **User Management:** View registered accounts and manage student accounts.
- **Authentication Logs:** Monitor login and registration activities.

---

## 🧠 Machine Learning Model

The application uses **Logistic Regression**, a supervised machine learning classification algorithm, to estimate the probability of student placement.

### Input Features

The model uses the following student attributes:

| Feature | Description |
|---|---|
| IQ | Student IQ score |
| Prev_Sem_Result | Previous semester result |
| CGPA | Cumulative Grade Point Average |
| Academic_Performance | Academic performance score |
| Internship_Experience | Previous internship experience |
| Extra_Curricular_Score | Extracurricular activity score |
| Communication_Skills | Communication skills score |
| Projects_Completed | Number of completed projects |

### Model Training Workflow

1. Load and explore the student placement dataset.
2. Perform data preprocessing and remove unnecessary columns.
3. Encode categorical variables.
4. Separate input features and target variable.
5. Split the dataset into training and testing sets.
6. Apply StandardScaler for feature scaling.
7. Train the Logistic Regression classification model.
8. Evaluate the model using classification metrics.
9. Experiment with different probability thresholds.
10. Save the trained model and preprocessing artifacts using Joblib.

### Model Artifacts

The following trained files are used by the application:

| File | Purpose |
|---|---|
| `placement_model.pkl` | Trained Logistic Regression model |
| `scaler.pkl` | StandardScaler preprocessing object |
| `features.pkl` | Ordered list of model input features |
| `threshold.pkl` | Saved prediction decision threshold |

The application loads these artifacts to generate predictions without retraining the model every time.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Machine Learning | Scikit-learn |
| ML Algorithm | Logistic Regression |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Model Serialization | Joblib |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

---

## 📂 Project Structure

```text
Student-Placement-Prediction/
│
├── app.py
├── auth.py
├── admin_users.py
├── predictor.py
├── simulator.py
├── history.py
├── profile.py
├── reviews.py
├── analytics.py
├── batch.py
├── about.py
│
├── placement.csv
│
├── placement_model.pkl
├── scaler.pkl
├── features.pkl
├── threshold.pkl
│
├── ap.ipynb
├── placement (1).ipynb
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

Follow these instructions to run CampusHire AI on your local machine.

### Prerequisites

- Python 3.11 or compatible Python version
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/Omkar-Utekar/Student-Internship-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Student-Internship-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
```

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

### 7. Open in Browser

Once Streamlit starts, open:

```text
http://localhost:8501
```

The CampusHire AI application will be available locally.

---

## 📊 Batch Prediction CSV Format

The Batch CSV Predictor accepts student records containing the following columns:

```csv
Student_Name,IQ,Prev_Sem_Result,CGPA,Academic_Performance,Internship_Experience,Extra_Curricular_Score,Communication_Skills,Projects_Completed
Aarav,110,8.2,8.4,8,Yes,7,8,4
Priya,95,6.5,6.8,6,No,4,5,1
```

The application generates:

- Placement probability percentage.
- Predicted placement status.
- Downloadable CSV containing prediction results.

A sample CSV template can also be downloaded directly from the application.

---

## 📈 Application Modules

| Module | Description |
|---|---|
| Authentication | Student registration and login |
| Placement Predictor | Individual student placement prediction |
| Skill Gap Simulator | What-if analysis and improvement suggestions |
| Prediction History | Previous prediction records |
| Profile Management | Student account and profile settings |
| Reviews & Ratings | Student feedback system |
| Batch Predictor | Bulk placement prediction |
| Analytics | Model coefficients and prediction trends |
| Admin Management | User management and authentication logs |
| About | Application and developer information |

---

## 🔮 Future Enhancements

- Integration with a cloud-based database.
- Improved authentication and authorization mechanisms.
- Deployment on Streamlit Community Cloud or another cloud platform.
- Integration of additional machine learning algorithms for model comparison.
- Advanced placement analytics and interactive visualizations.
- Automated career recommendations based on individual student profiles.
- Integration with real-time placement and recruitment data.

---

## 👨‍💻 Developer

**Omkar Utekar**

Project: CampusHire AI – Student Placement Prediction & Career Readiness Portal

GitHub: [Omkar-Utekar](https://github.com/Omkar-Utekar)

---

## ⭐ Acknowledgements

This project was developed to demonstrate the practical application of Machine Learning, Python, and interactive web development in the domain of student placement prediction and career readiness.

**If you find this project useful, consider giving the repository a star!** ⭐
