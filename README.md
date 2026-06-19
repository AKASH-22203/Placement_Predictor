# Placement Predictor (Streamlit)

A simple Streamlit web app that predicts a student's placement probability using a pre-trained ML model.

## Features

- Input student details (CGPA, aptitude, communication, internship, attendance, technical skills, backlogs, projects)
- Shows placement probability
- Generates improvement suggestions based on the entered values

## Project Structure

- `app.py` — Streamlit UI + inference
- `train.py` — Training script to build the model (RandomForest)
- `utils.py` — Helper functions (e.g., suggestions)
- `model/model.pkl` — Trained model file
- `data/student_data.csv` — Training dataset
- `requirments.txt` — Python dependencies

## Prerequisites

- Python 3.9+ recommended

## Install Dependencies

> From the project root folder (`Placement_Predictor`):

```bash
python -m pip install -r requirments.txt
```

## Run the App

Use the command exactly as follows:

```bash
python -m streamlit run app.py
```

Then open the local URL shown in the terminal (usually `http://localhost:8501`).

## (Optional) Train the Model

If you want to retrain the model:

```bash
python train.py
```

This will save the trained model to:

- `model/model.pkl`

## Notes

- The app loads the model from `model/model.pkl` on startup.
- If you change the dataset or feature columns, retrain the model before running the Streamlit app.
