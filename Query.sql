CREATE DATABASE healthcare;

USE healthcare;

-- Patients table
CREATE TABLE Patients (
    Patient_ID INT AUTO_INCREMENT PRIMARY KEY, -- Primary key for Patients
    Name VARCHAR(255),
    Age INT,
    Gender VARCHAR(10),
    BloodType VARCHAR(5)
);

-- Medical Conditions table
CREATE TABLE MedicalConditions (
    Condition_ID INT AUTO_INCREMENT PRIMARY KEY, -- Primary key for MedicalConditions
    Patient_ID INT NOT NULL, -- Foreign key referencing Patients table
    Medical_Condition VARCHAR(255),
    Admission_Type VARCHAR(50),
    Medication VARCHAR(255),
    Test_Results TEXT,
    FOREIGN KEY (Patient_ID) REFERENCES Patients(Patient_ID) -- Foreign key constraint
);

-- Admissions table
CREATE TABLE Admissions (
    Admission_ID INT AUTO_INCREMENT PRIMARY KEY,  -- Unique primary key for Admissions
    Admission_Type VARCHAR(255),
    Patient_ID INT NOT NULL,  -- Foreign key referencing Patients table
    Admission_Date DATE,
    Discharge_Date DATE,
    Scheduled_Date DATE,
    Hospital VARCHAR(255),
    Billing_Amount FLOAT,
    FOREIGN KEY (Patient_ID) REFERENCES Patients(Patient_ID)  -- Foreign key constraint
);
