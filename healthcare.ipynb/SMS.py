import pandas as pd
from twilio.rest import Client
from datetime import datetime, timedelta
import time
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Securely load Twilio credentials
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
from_phone = os.getenv("TWILIO_PHONE")

# Initialize Twilio Client
client = Client(account_sid, auth_token)

# Load CSV file
csv_file = r"C:\Users\user\Desktop\Healthcare\healthcare dataset.csv"
data = pd.read_csv(csv_file)

# Send SMS function
def send_sms(to_phone, message):
    try:
        client.messages.create(
            body=message,
            from_=from_phone,
            to=to_phone
        )
        print(f"Message sent to {to_phone}")
        return True
    except Exception as e:
        print(f"Error sending to {to_phone}: {e}")
        return False

# Retry mechanism
def send_sms_with_retry(to_phone, message, retries=3):
    for attempt in range(retries):
        if send_sms(to_phone, message):
            return True
        print(f"Retrying ({attempt + 1}/{retries})...")
        time.sleep(5)
    print(f"Failed to send to {to_phone}")
    return False

# Main logic to send reminders
def send_reminders():
    today = datetime.today()
    for _, row in data.iterrows():
        try:
            scheduled_date = pd.to_datetime(row['Scheduled Date'], dayfirst=True, errors='coerce')
            if pd.isna(scheduled_date):
                continue

            contact_number = row.get('Contact Number')
            patient_name = row.get('Name', 'Patient')

            if not contact_number:
                continue

            if today.date() == (scheduled_date - timedelta(days=1)).date():
                message = f"Hello {patient_name}, this is a reminder for your appointment on {scheduled_date.strftime('%Y-%m-%d')}."
                send_sms_with_retry(contact_number, message)
        except Exception as e:
            print(f"Error processing row: {e}")

send_reminders()
