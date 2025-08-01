# 🏥 Healthcare Appointment Analytics

A complete solution for sending **automated appointment reminders** via **SMS (Twilio)** and **email (Gmail SMTP)** using patient scheduling data. The project also includes analytical reports (Power BI) and SQL queries for deeper insights.

---

## 📌 Features

- 📤 SMS Reminders 1 day before appointment (Twilio API)
- 📧 Email Reminders with personalization (Gmail SMTP)  
- 📊 Power BI report for no-show analysis
- 📁 Dual-format dataset: CSV & Excel
- 🔐 Secure credentials via `.env` file
- ♻️ Retry mechanism for failed SMS deliveries

---

## 🗂️ Project Structure

```
Healthcare-Appointment-Analytics/
│
├── healthcare dataset.csv          # Input dataset
├── healthcare dataset.xlsx         # Alternate dataset format
├── Healthcare.pbix                 # Power BI report
├── mysql.sql                       # MySQL schema
├── Query.sql                       # SQL for analytics
├── README.md                       # This file
├── .gitignore                      # Git exclusion rules
├── .vscode/                        # Editor settings (optional)
├── healthcare.ipynb/               # Jupyter notebook with logic
│   ├── SMS.py                      # Script to send SMS
│   └── send_email.py               # Script to send email
└── .env (not committed)            # Environment variables
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/Ishmeet13/HealthCare-Appointment-Analytics.git
cd HealthCare-Appointment-Analytics
```

### 2. Install Requirements
We recommend using a virtual environment:

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` yet:
```bash
pip install pandas twilio python-dotenv
```

### 3. Configure .env File
Create a `.env` file in the root of the project:

```env
# Twilio Credentials
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE=+1234567890

# Gmail SMTP (App Password required)
GMAIL_SENDER=youremail@gmail.com  
GMAIL_APP_PASSWORD=your_app_password
```

⚠️ **Important**: If you use Gmail, enable 2-Factor Authentication and generate an App Password for this script to work.

---

## ▶️ How to Use

### 📤 Send SMS Reminders
```bash
python healthcare.ipynb/SMS.py
```

### 📧 Send Email Reminders  
```bash
python healthcare.ipynb/send_email.py
```

Both scripts check the dataset and send reminders 1 day before the appointment date.

---

## 🧪 Sample Dataset Format

| Name       | Email                 | Contact Number | Scheduled Date | Hospital           |
|------------|-----------------------|----------------|----------------|--------------------|
| John Smith | john@example.com      | +11234567890   | 14-08-2025     | City Hospital      |
| Jane Doe   | jane.doe@example.com  | +19876543210   | 18-08-2025     | Green Valley Med   |

---

## 🛡️ Security Notes

- Secrets (Twilio/Gmail credentials) are stored in `.env` and should **never** be committed.
- `.env` is already listed in `.gitignore`.
- All previously committed secrets have been scrubbed using BFG Repo-Cleaner.

---

## 🛠️ Technologies Used

- **Python 3.10+**
- **Pandas**
- **Twilio API**
- **Gmail SMTP**
- **Power BI**
- **MySQL**
- **dotenv**

---

## 📊 Analytics & Reporting

The project includes comprehensive analytics capabilities:

- **Power BI Dashboard**: Visual insights into appointment patterns, no-show rates, and hospital performance
- **SQL Queries**: Pre-built queries for data analysis and reporting
- **MySQL Schema**: Structured database design for scalable data storage

---

## 🚀 Getting Started

1. **Set up your credentials** in the `.env` file
2. **Run the SMS script** to send text reminders
3. **Run the email script** to send email notifications  
4. **Open the Power BI file** to view analytics dashboard
5. **Use SQL queries** for custom data analysis

---

## 📬 Contact

For any questions or issues, please [open an issue](https://github.com/Ishmeet13/HealthCare-Appointment-Analytics/issues) on GitHub.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ **If you find this project helpful, please give it a star!** ⭐
