
# 🛡️ DDoS Detection System

## 1. Project Overview

The DDoS Detection System is a Machine Learning-based application designed to identify and classify network traffic using a Random Forest Classifier.

A Distributed Denial of Service (DDoS) attack occurs when multiple systems generate excessive traffic towards a target server or network, making its services unavailable to legitimate users.

This project analyzes network traffic features and predicts the corresponding traffic class using a trained Machine Learning model.

The system provides a user-friendly Streamlit interface for entering network traffic features and viewing prediction results.

## 2. Objectives

- Detect and classify network traffic using Machine Learning.
- Identify different categories of network traffic.
- Provide real-time predictions through a web interface.
- Build a scalable application using FastAPI and Streamlit.
- Containerize the application using Docker.
- Implement CI/CD automation using GitHub Actions.
- Deploy the application for public access.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| Scikit-learn | Machine Learning |
| Random Forest | Classification Algorithm |
| Streamlit | Frontend Interface |
| FastAPI | Backend API |
| Uvicorn | API Server |
| Docker | Containerization |
| Docker Compose | Multi-container Management |
| Git & GitHub | Version Control |
| GitHub Actions | CI/CD Automation |
| Pytest | API Testing |
| uv | Python Package Management |

## 4. System Architecture

The project consists of the following major components:

1. Dataset Processing
2. Machine Learning Model
3. FastAPI Backend
4. Streamlit Frontend
5. Docker Containerization
6. CI/CD Pipeline

### Architecture Flow

```text
             Network Traffic Dataset
                       |
                       v
              Data Preprocessing
                       |
                       v
              Feature Extraction
                       |
                       v
             Random Forest Model
                       |
                       v
                 rf_model.pkl
                       |
             ---------------------
             |                   |
             v                   v
       FastAPI Backend     Streamlit Frontend
             |                   |
             v                   v
        /predict API       User Input Table
             |                   |
             v                   v
          Prediction        Prediction Result
```

Note: The FastAPI architecture is used when running the frontend and backend together. The current standalone Streamlit deployment loads the pickle model directly without calling FastAPI.

## 5. Machine Learning Model

This project uses the Random Forest Classifier.

Random Forest is an ensemble learning algorithm that combines multiple decision trees to produce a classification result.

### Working Process

1. Collect network traffic data.
2. Preprocess the dataset.
3. Extract relevant network traffic features.
4. Train the Random Forest model.
5. Evaluate model performance.
6. Save the trained model as a pickle file.
7. Load the model into the application.
8. Predict the traffic class for new input data.

### Model File

```text
models/
    rf_model.pkl
```

The model accepts 19 network traffic features.

### Prediction Classes

The model returns one of three class labels:

- Class 0
- Class 1
- Class 2

The exact meaning of each class depends on the label mapping used during model training.

## 6. Network Traffic Features

The application accepts 19 input features:

1. Destination Port
2. Flow Duration
3. Total Fwd Packets
4. Total Backward Packets
5. Total Length of Fwd Packets
6. Total Length of Bwd Packets
7. Flow Bytes/s
8. Flow Packets/s
9. Flow IAT Mean
10. Packet Length Mean
11. SYN Flag Count
12. ACK Flag Count
13. Fwd Packet Length Max
14. Bwd Packet Length Max
15. Fwd IAT Mean
16. Bwd Packet Length Mean
17. Fwd Header Length
18. Bwd Header Length
19. PSH Flag Count

The feature names and order must match the model's training data.

## 7. Frontend – Streamlit

Streamlit provides an interactive web interface.

### Frontend Features

- Displays 19 network traffic features in a table.
- Allows users to enter numerical values.
- Validates input values.
- Loads the trained Random Forest model.
- Displays the predicted class.
- Provides a simple and user-friendly interface.

### Run Streamlit

```bash
uv run streamlit run frontend/streamlit.py
```

Application URL:

```text
http://localhost:8501
```

## 8. Backend – FastAPI

FastAPI provides REST API endpoints for model prediction.

### Main Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| /health | GET | Check backend health |
| /predict | POST | Predict network traffic class |

### Run FastAPI

```bash
uv run uvicorn apps.main:app --reload --host 0.0.0.0 --port 8000
```

API URL:

```text
http://localhost:8000
```

API Documentation:

```text
http://localhost:8000/docs
```

## 9. Docker Containerization

Docker is used to package the application and its dependencies into containers.

Docker Compose manages the frontend and backend services.

### Run Docker Compose

```bash
docker compose up --build
```

### Stop Containers

```bash
docker compose down
```

### Check Running Containers

```bash
docker compose ps
```

### Application Ports

| Service | Port |
|---|---|
| Streamlit Frontend | 8501 |
| FastAPI Backend | 8000 |

## 10. Testing

Pytest is used to test the backend API.

### Run Tests

```bash
uv run pytest test/ -v
```

Tests include:

- Backend health check.
- Prediction endpoint.
- Prediction response validation.

## 11. CI/CD Pipeline

GitHub Actions is used to automate the testing and build process.

### CI/CD Workflow

1. Developer pushes code to GitHub.
2. GitHub Actions detects the changes.
3. Dependencies are installed.
4. Automated tests are executed.
5. Docker images are built.
6. The workflow reports success or failure.

The workflow is configured in:

```text
.github/workflows/cd.yml
```

Note: The current workflow automates testing and Docker builds. Cloud deployment is configured separately.

## 12. Project Folder Structure

```text
ddos/
│
├── .github/
│   └── workflows/
│       └── cd.yml
│
├── apps/
│   └── main.py
│
├── dataset/
│
├── frontend/
│   └── streamlit.py
│
├── models/
│   └── rf_model.pkl
│
├── notebook/
│
├── src/
│
├── test/
│   └── test_api.py
│
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

## 13. Deployment

The Streamlit frontend can be deployed using Streamlit Community Cloud.

### Deployment Steps

1. Push the project to GitHub.
2. Visit https://share.streamlit.io/
3. Connect your GitHub account.
4. Select the repository.
5. Select the main branch.
6. Set the main file path:

```text
frontend/streamlit.py
```

7. Click Deploy.

For standalone deployment, ensure the `models/rf_model.pkl` file is included in the repository and is accessible to the application.

The FastAPI backend requires a separate hosting service if the deployed frontend is configured to call the API.

## 14. Advantages

- Automated network traffic classification.
- Machine Learning-based prediction.
- User-friendly web interface.
- Fast prediction using a trained model.
- Modular frontend and backend architecture.
- Docker-based application deployment.
- Automated testing through GitHub Actions.

## 15. Future Enhancements

- Real-time network traffic monitoring.
- Integration with live packet capture tools.
- Advanced Machine Learning and Deep Learning models.
- Improved model accuracy and performance evaluation.
- Automated attack alerts.
- Network traffic visualization dashboard.
- Cloud-based backend deployment.
- Enhanced security monitoring.

## 16. Conclusion

The DDoS Detection System demonstrates how Machine Learning can be applied to network traffic classification.

By combining a Random Forest Classifier, Streamlit, FastAPI, Docker, and GitHub Actions, the project provides a modular application for analyzing network traffic and predicting its class.

The project can be further enhanced with real-time traffic monitoring, advanced classification techniques, and automated security alerts.

---

## Author

**Project:** DDoS Detection System

**Repository:** https://github.com/JacobJerin/ddos

**Domain:** Machine Learning | Cybersecurity | MLOps
