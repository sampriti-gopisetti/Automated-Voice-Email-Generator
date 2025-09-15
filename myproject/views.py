import os
import json
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect
from collections import Counter
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from django.conf import settings
from datetime import datetime, timedelta
import matplotlib

matplotlib.use('Agg')  # Ensure this is set before importing pyplot

# Load the pre-trained model
model_filename = os.path.join('media', r'C:\Users\samar.LAPTOP-SGU6L41S\Documents\DS1\DataScienceProject\email_prediction_model.pkl')
model = joblib.load(model_filename)

def respond(response_text):
    try:
        tts = gTTS(text=response_text, lang='en')
        audio_file = 'response.mp3'
        tts.save(audio_file)
        playsound(audio_file)
        os.remove(audio_file)
    except Exception as e:
        print(f"Error in gTTS: {e}")

def start():
    respond("Hello your Majesty, How may I help you?")

def predict_mail(keywords):
    prediction = model.predict([keywords])
    return prediction[0]

def send_email(subject, body, to_email):
    SMTP_SERVER = 'smtp.gmail.com'
    SMTP_PORT = 587
    SMTP_USERNAME = 'samarthmandegere@gmail.com'  # Replace with your Gmail address
    SMTP_PASSWORD = 'teii htry lzxj fpjn'  # Replace with your app-specific password

    from_email = SMTP_USERNAME

    message = MIMEMultipart()
    message['From'] = from_email
    message['To'] = to_email
    message['Subject'] = subject
    message.attach(MIMEText(body, 'plain'))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USERNAME, SMTP_PASSWORD)
        server.send_message(message)
        server.quit()
        return 'Email sent successfully!'
    except Exception as e:
        print(f'Failed to send email: {e}')
        return f'Failed to send email: {e}'

email_data = {'sampriti': 'sampriti.gopisetti@gmail.com',
              'samarth': 'samarthmandegere@gmail.com',
              'sahit': 'sahit30603@gmail.com'}

def extract_subject(mail_content):
    lines = mail_content.split('\n')
    for line in lines:
        if line.startswith('Subject:'):
            return line.replace('Subject:', '').strip()
    return 'No subject found'

@csrf_exempt
def process_speech(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            command = data.get("command", "").lower()
            print(f"Received command: {command}")

            if "flash" in command:
                if "exit" in command:
                    respond("Goodbye!, Exiting the application")
                    perform_data_visualization_and_model_training()
                    return JsonResponse({"message": "Application exiting...", "redirect": "/visualizations/"})
                
                elif "don't" in command or "dont" in command:
                    respond("Nice trick! wont send")
                    return JsonResponse({"message": "Nice trick! won't send an email"})
                
                try:
                    # Extract recipient and keywords from the command
                    parts = command.split("email to")[1].strip().split(" on ")
                    recipient = parts[0].strip().lower()
                    keywords = parts[1].strip()

                    if recipient in email_data:
                        predicted_mail = predict_mail(keywords)

                        # Check if the email requires dates and replace placeholders
                        if "[start date]" in predicted_mail or "[end date]" in predicted_mail or "[original date]" in predicted_mail or "[new date]" in predicted_mail or "[date]" in predicted_mail:
                            presentday = datetime.now()
                            time = "9:00 AM"
                            tomorrow = presentday + timedelta(1)
                            start_date = tomorrow.strftime('%d-%m-%Y')
                            day_after = presentday + timedelta(3)
                            end_date = day_after.strftime('%d-%m-%Y')

                            # Replace placeholders with actual dates
                            predicted_mail = predicted_mail.replace("[start date]", start_date)
                            predicted_mail = predicted_mail.replace("[original date]", start_date)
                            predicted_mail = predicted_mail.replace("[date]", start_date)
                            predicted_mail = predicted_mail.replace("[end date]", end_date)
                            predicted_mail = predicted_mail.replace("[new date]", end_date)
                            predicted_mail = predicted_mail.replace("[time]", time)

                        predicted_mail = predicted_mail.replace("[Your Name]", "Samarth M N")
                        subject = extract_subject(predicted_mail)
                        body = predicted_mail
                        to_email = email_data[recipient]
                        email_status = send_email(subject, body, to_email)

                        # Create response based on email sending status
                        if "successfully" in email_status.lower():
                            response_message = "Email sent successfully!"
                        else:
                            response_message = "Email sending failed."

                        response_text = f"Sending an email to {recipient} on {keywords}. Email content: {predicted_mail}. Status: {email_status}"
                        respond(response_text)

                        response_data = {
                            "message": response_message,
                            "email_content": predicted_mail,
                            "status": email_status
                        }
                        return JsonResponse(response_data)
                    else:
                        respond("Recipient not found.")
                        return JsonResponse({"error": "Recipient not found."})
                except (IndexError, KeyError) as e:
                    print(f"Error parsing command: {e}")
                    traceback.print_exc()  # Print the stack trace for debugging
                    respond("Could not parse the command properly.")
                    return JsonResponse({"error": "Could not parse the command properly."})
            else:
                respond("Sorry, I'm not sure how to handle that command.")
                return JsonResponse({"error": "Sorry, I'm not sure how to handle that command."})
        except json.JSONDecodeError as e:
            print(f"JSON decode error: {e}")
            traceback.print_exc()  # Print the stack trace for debugging
            return JsonResponse({"error": "Invalid JSON format."})
        except Exception as e:
            print(f"Unexpected error: {e}")
            traceback.print_exc()  # Print the stack trace for debugging
            return JsonResponse({"error": f"An unexpected error occurred: {e}"})
    else:
        return HttpResponse(status=405)  # Method not allowed

def perform_data_visualization_and_model_training():
    # Create a directory for saved plots if it doesn't exist
    plot_dir = os.path.join(settings.MEDIA_ROOT, 'plots')
    os.makedirs(plot_dir, exist_ok=True)

    # Load the CSV file
    file_path = 'Dataset.csv'
    data = pd.read_csv(file_path)

    # Combine 'Type' and 'Keywords' into a single feature
    data['Combined'] = data['Type'] + ' ' + data['Keywords']
    X = data['Combined']
    y = data['Sample Mail']

    # Data visualization
    # Plot the distribution of email types
    plt.figure(figsize=(10, 6))
    sns.countplot(y=data['Type'], palette='viridis')
    plt.title('Distribution of Email Types')
    plt.xlabel('Email Type')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.savefig(os.path.join(plot_dir, 'email_types_distribution.png'))
    plt.close()

    # Plot the top 20 keywords in the dataset
    all_keywords = ' '.join(data['Keywords']).split()
    common_keywords = Counter(all_keywords).most_common(20)
    keywords, counts = zip(*common_keywords)
    plt.figure(figsize=(14, 7))
    sns.barplot(x=list(counts), y=list(keywords), palette='viridis')
    plt.title('Top 20 Keywords in the Dataset')
    plt.xlabel('Count')
    plt.ylabel('Keyword')
    plt.savefig(os.path.join(plot_dir, 'top_keywords.png'))
    plt.close()

    # Plot the length of sample mails
    data['Mail Length'] = data['Sample Mail'].apply(len)
    plt.figure(figsize=(10, 6))
    sns.histplot(data['Mail Length'], bins=30, kde=True, color='purple')
    plt.title('Distribution of Email Lengths')
    plt.xlabel('Length of Email')
    plt.ylabel('Frequency')
    plt.savefig(os.path.join(plot_dir, 'email_lengths_distribution.png'))
    plt.close()

    # Plot the number of unique keywords
    unique_keywords = [len(set(keywords.split(','))) for keywords in data['Keywords']]
    plt.figure(figsize=(10, 6))
    sns.histplot(unique_keywords, bins=20, kde=True, color='orange')
    plt.title('Distribution of Number of Unique Keywords per Email')
    plt.xlabel('Number of Unique Keywords')
    plt.ylabel('Frequency')
    plt.savefig(os.path.join(plot_dir, 'unique_keywords_distribution.png'))
    plt.close()

    # Create and train the model
    model = make_pipeline(CountVectorizer(), MultinomialNB())
    model.fit(X, y)

    # Save the trained model to a file
    model_filename = os.path.join(settings.MEDIA_ROOT, 'email_prediction_model.pkl')
    joblib.dump(model, model_filename)
    print(f"Model saved to {model_filename}")

@csrf_exempt
def listen_for_command(request):
    if request.method == 'POST':
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print("Recognized command:", command)
            return JsonResponse({"command": command.lower()})
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return JsonResponse({"error": "Could not understand audio. Please try again."})
        except sr.RequestError:
            print("Unable to access the Google Speech Recognition API.")
            return JsonResponse({"error": "Unable to access the Google Speech Recognition API."})
        except RuntimeError as e:
            print(f"Runtime error in speech_recognition: {e}")
            return JsonResponse({"error": "Runtime error occurred."})
        except Exception as e:
            print(f"Unexpected error in speech_recognition: {e}")
            return JsonResponse({"error": "An unexpected error occurred."})
    else:
        return HttpResponse(status=405)  # Method not allowed

def home(request):
    return render(request, 'index.html')

def visualization_view(request):
    plot_urls = {
        'email_types_distribution': 'plots/email_types_distribution.png',
        'top_keywords': 'plots/top_keywords.png',
        'email_lengths_distribution': 'plots/email_lengths_distribution.png',
        'unique_keywords_distribution': 'plots/unique_keywords_distribution.png'
    }
    
    context = {
        'plot_urls': plot_urls,
        'MEDIA_URL': settings.MEDIA_URL
    }
    return render(request, 'visualizations.html', context)