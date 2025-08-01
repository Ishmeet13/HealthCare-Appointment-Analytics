import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os

load_dotenv()

df = pd.read_csv(r"C:\Users\user\Desktop\Healthcare\healthcare dataset.csv")

# Load secure credentials
smtp_server = "smtp.gmail.com"
smtp_port = 587
sender_email = os.getenv("GMAIL_SENDER")
sender_password = os.getenv("GMAIL_APP_PASSWORD")

def send_email(recipient_email, subject, body):
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = recipient_email
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_email, message.as_string())
        print(f"Email sent to {recipient_email}")
    except Exception as e:
        print(f"Failed to send email to {recipient_email}: {str(e)}")

template = """
Hello {patient_name},

Hope you're doing well. This is a reminder that your next appointment is scheduled on {appointment_date} at {hospital_name}.

Kind regards,  
Team Healthcare
"""

today = datetime.today()

for _, row in df.iterrows():
    try:
        patient_name = row.get('Name', 'Patient')
        recipient_email = row.get('Email')
        scheduled_date = pd.to_datetime(row.get('Scheduled Date'), format='%d-%m-%Y', errors='coerce')

        if pd.isna(scheduled_date) or pd.isna(recipient_email):
            continue

        if today.date() == (scheduled_date - timedelta(days=1)).date():
            body = template.format(
                patient_name=patient_name,
                appointment_date=scheduled_date.strftime('%Y-%m-%d'),
                hospital_name=row.get('Hospital', 'our clinic')
            )
            send_email(recipient_email, "Appointment Reminder", body)
    except Exception as e:
        print(f"Error processing email row: {e}")
