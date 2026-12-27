# California House Price Prediction API

A Machine Learning-based House Price Prediction REST API built using **Python, FastAPI, and Random Forest Regression**. The API accepts housing-related input features and predicts the estimated house value.

## Project Overview

This project uses the California Housing dataset to train a Random Forest Regression model. The trained model is integrated with FastAPI to provide real-time predictions through REST API endpoints.

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Uvicorn

## Project Structure

```text
house_pred_api/
│
├── main.py
├── requirements.txt
├── house.features.joblib
├── .gitignore
└── README.md
```

**Model file:** `house_model.joblib` (approximately 145 MB) is stored separately on Google Drive because it exceeds GitHub's standard 100 MB file limit.

## Input Features

The API accepts eight input features:

| Feature | Description |
|---|---|
| MedInc | Median income |
| HouseAge | Median house age |
| AveRooms | Average rooms per household |
| AveBedrms | Average bedrooms per household |
| Population | Block group population |
| AveOccup | Average household occupancy |
| Latitude | Geographical latitude |
| Longitude | Geographical longitude |

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd house_pred_api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download `house_model.joblib` from the project's Google Drive storage and place it in the project folder alongside `main.py`.

## Run the API

```bash
python -m uvicorn main:app --reload
```

Open the following URLs:

- Home: http://127.0.0.1:8000/
- Health Check: http://127.0.0.1:8000/health
- API Documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home page |
| GET | `/health` | Check API status |
| POST | `/predict` | Predict house price |

## Prediction Example

Example JSON request:

```json
{
  "MedInc": 5.0,
  "HouseAge": 20,
  "AveRooms": 6.0,
  "AveBedrms": 1.0,
  "Population": 1000,
  "AveOccup": 3.0,
  "Latitude": 34.05,
  "Longitude": -118.25
}
```

The API returns the predicted house price in USD.

## Machine Learning Model

- Algorithm: Random Forest Regressor
- Dataset: California Housing Dataset
- Model persistence: Joblib
- Prediction interface: FastAPI REST API

## Future Improvements

- Deploy the API to a cloud platform.
- Integrate a web-based user interface.
- Improve prediction performance through model optimization.
- Add more housing-related analytics.

## Author

Developed as a Machine Learning and API development project.
