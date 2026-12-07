# EV Range Predictor

A machine learning web app that estimates the driving range (in km) of an electric vehicle from its core technical specifications.

## Model & Features

The app uses a tuned **XGBoost Regressor** (`models/ev_range_model.joblib`) trained on seven vehicle specification features:

- Battery capacity (`kWh`)
- Energy efficiency (`Wh/km`)
- Top speed (`km/h`)
- 0–100 km/h acceleration (`s`)
- Exterior dimensions: length, width, and height (`mm`)

## Project Structure

```text
├── .streamlit/
│   └── config.toml
├── models/
│   └── ev_range_model.joblib
├── src/
│   ├── predict.py
│   └── train_model.py
├── app.py
├── requirements.txt
└── README.md
```

## Setup & Usage

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

4. Optional — run a quick CLI prediction check:

   ```bash
   python src/predict.py
   ```

## Retraining

To retrain the model from scratch, place `electric_vehicles_spec_2025.csv` in a `data/` directory at the project root and run:

```bash
cd src
python train_model.py
```
