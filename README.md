# Crop Yield Predictor

A full-stack machine learning application that predicts crop yield based on agricultural parameters using a trained ML model. The project combines a FastAPI backend with an interactive HTML/CSS/JavaScript frontend.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Input Parameters](#input-parameters)

## Features

- **ML-Powered Predictions**: Uses a trained scikit-learn model to predict crop yield in tons per hectare
- **RESTful API**: FastAPI backend with CORS support for seamless frontend integration
- **Responsive UI**: Modern, user-friendly web interface built with vanilla HTML/CSS/JavaScript
- **Form Validation**: Comprehensive input validation and error handling
- **Health Check Endpoint**: Built-in system monitoring capability

## Tech Stack

### Backend
- **Framework**: FastAPI 0.111.0
- **Server**: Uvicorn 0.29.0
- **ML Libraries**: scikit-learn, pandas, joblib
- **Data Processing**: NumPy, SciPy
- **Validation**: Pydantic

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS variables and animations
- **JavaScript (ES6+)** - Form handling and API integration
- **Font**: Google Fonts (Outfit)

## Project Structure

```
module-01/
├── backend/
│   ├── app.py                      # FastAPI application
│   ├── requirements.txt            # Python dependencies
│   ├── venv/                       # Virtual environment
│   └── model/
│       ├── crop_yield_model.joblib # Trained ML model
│       ├── crop_yield.csv          # Training dataset
│       ├── main.ipynb              # Model training notebook
│       └── main1.ipynb             # Additional analysis
├── frontend/
│   ├── index.html                  # HTML structure
│   ├── style.css                   # Styling
│   └── script.js                   # Client-side logic
└── task/                           # Reference images
```

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Frontend Setup

No installation required. The frontend is a static web application.

## Usage

### Starting the Backend

1. Ensure your virtual environment is activated (see Backend Setup step 2)

2. Navigate to the backend directory:
```bash
cd backend
```

3. Start the FastAPI server:
```bash
python app.py
```

The API will be available at `http://localhost:8000`

### Accessing the Frontend

1. Open the frontend directory in your file explorer

2. Open `index.html` in your web browser

3. Fill in the agricultural parameters and click "Predict Yield"

### API Documentation

Once the backend is running, interactive API documentation is available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Documentation

### Health Check

**Endpoint**: `GET /health`

**Response**:
```json
{
  "status": "ok",
  "model_loaded": true
}
```

### Crop Yield Prediction

**Endpoint**: `POST /predict`

**Request Body**:
```json
{
  "rainfall_mm": 120.5,
  "temperature_celsius": 25.0,
  "fertilizer_used": 1,
  "irrigation_used": 1,
  "days_to_harvest": 90,
  "region": "north",
  "soil_type": "loam",
  "crop": "wheat",
  "weather_condition": "sunny"
}
```

**Response**:
```json
{
  "predicted_yield": 4.235,
  "unit": "tons_per_hectare"
}
```

**Status Codes**:
- `200`: Successful prediction
- `500`: Prediction error

## Input Parameters

| Parameter | Type | Range | Description |
|-----------|------|-------|-------------|
| `rainfall_mm` | Float | ≥ 0 | Total rainfall in millimeters |
| `temperature_celsius` | Float | Any | Average temperature in Celsius |
| `fertilizer_used` | Integer | 0-1 | 0 = No, 1 = Yes |
| `irrigation_used` | Integer | 0-1 | 0 = No, 1 = Yes |
| `days_to_harvest` | Integer | ≥ 1 | Days until harvest |
| `region` | String | north, south, east, west | Geographic region |
| `soil_type` | String | sandy, clay, loam, silt, peaty, chalky | Type of soil |
| `crop` | String | cotton, rice, barley, soybean, wheat, maize | Crop type |
| `weather_condition` | String | sunny, rainy, cloudy | Current weather |

## Notes

- **CORS**: Currently configured to allow all origins (`allow_origins=["*"]`). For production, restrict this to your frontend domain
- **Model Loading**: The model is loaded on server startup. Ensure `model/crop_yield_model.joblib` exists
- **Error Handling**: The API provides detailed error messages for debugging

---

**Made with ❤️ for agricultural innovation**
