# Sigmavalue Full Stack Developer Assignment - Real Estate Analysis Chatbot

A web-based chatbot interface to analyze real estate data using Django (Backend) and React (Frontend).

## Overview
This project allows users to query real estate data for specific localities (e.g., "Analyze Wakad", "Compare Aundh and Baner"). It processes an Excel dataset and returns:
1. A natural language summary.
2. A trend chart (Price/Demand).
3. A detailed data table.

## Tech Stack
- **Backend**: Django, Django REST Framework, Pandas
- **Frontend**: React (Vite), Bootstrap 5, Recharts, Axios
- **Data**: Excel (.xlsx)

## Folder Structure
- `backend/`: Django project and app (`real_estate`).
- `frontend/`: React application.

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+

### 1. Backend Setup
1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   # Or manually: pip install django djangorestframework django-cors-headers pandas openpyxl
   ```
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Start the server:
   ```bash
   python manage.py runserver
   ```
   The API will be available at `http://127.0.0.1:8000/`.

### 2. Frontend Setup
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
4. Open your browser at the URL shown (usually `http://localhost:5173`).

## Usage
1. Open the React app in your browser.
2. In the input box, type a query. Examples:
   - **Single Area**: "Analyze Wakad"
   - **Comparison**: "Compare Ambegaon Budruk and Aundh"
   - **Growth**: "Show price growth for Akurdi last 3 years"
3. Click "Analyze" or press Enter.
4. View the Summary, Chart, and Table results.

## Assumptions
- The Excel file is located at `backend/real_estate/data/real_estate_data.xlsx`.
- The Excel file has columns: `year`, `area`, `price`, `demand`, `size`.
- Queries are case-insensitive but area names should match those in the dataset (Wakad, Akurdi, Ambegaon Budruk, Aundh).

## Demo Video Notes
- Show starting the backend and frontend servers.
- Open the app in the browser.
- Type "Analyze Wakad" -> Show results.
- Type "Compare Wakad and Aundh" -> Show comparison chart.
- Type "Growth of Akurdi last 3 years" -> Show growth stats.
