# Automated Voice Email Generator

This project is an Automated Voice Email Generator that leverages data science and web technologies to analyze, visualize, and predict email content. It provides a web interface for users to interact with email data, view visualizations, and generate email responses using machine learning models.

## Features
- Email data analysis and visualization
- Email type and keyword distribution plots
- Email length analysis
- Machine learning model for email response prediction
- Audio response generation (MP3)
- Django-based web application

## Project Structure
```
├── Dataset.csv                  # Email dataset
├── db.sqlite3                   # SQLite database
├── email_prediction_model.pkl   # Trained ML model
├── media/                       # Media files (models, plots)
├── myproject/                   # Django project files
├── static/                      # Static files (CSS, JS, plots)
├── templates/                   # HTML templates
├── manage.py                    # Django management script
├── ... (other files)
```

## Setup Instructions
1. **Clone the repository:**
   ```sh
   git clone https://github.com/sampriti-gopisetti/Automated-Voice-Email-Generator.git
   cd Automated-Voice-Email-Generator
   ```
2. **Install dependencies:**
   - Create a virtual environment (optional but recommended)
   - Install required Python packages:
     ```sh
     pip install -r requirements.txt
     ```
   - If `requirements.txt` is missing, install Django and other dependencies manually:
     ```sh
     pip install django matplotlib scikit-learn numpy pandas
     ```
3. **Run migrations:**
   ```sh
   python manage.py migrate
   ```
4. **Start the development server:**
   ```sh
   python manage.py runserver
   ```
5. **Access the app:**
   Open your browser and go to `http://127.0.0.1:8000/`

## Usage
- View email data visualizations on the dashboard
- Predict email responses using the trained model
- Download or listen to generated audio responses

## Configuration
- In `myproject/views.py`, set your Gmail/app credentials for sending emails:
   - Replace `SMTP_USERNAME` with your own email address.
   - Replace `SMTP_PASSWORD` with your Gmail App Password (recommended) or SMTP password.
- Also update the `email_data` mapping to include your friend's name as the key and their email address as the value. Example:
   ```python
   email_data = {
         'john': 'john@example.com',
         'jane': 'jane@example.com',
   }
   ```
Note: For Gmail, you must use an App Password if 2-Step Verification is enabled.

## Visualizations
- Email lengths distribution
- Email types distribution
- Top keywords
- Unique keywords distribution
