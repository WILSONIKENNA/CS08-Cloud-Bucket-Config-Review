# 🔐 CS08 Cloud Bucket Config Review

A beginner–intermediate cybersecurity capstone project for assessing common cloud storage bucket security misconfigurations.

## 📌 Project Overview

Cloud storage buckets can expose sensitive information when they are incorrectly configured. Common problems include public access, missing encryption, weak access controls, disabled versioning, and insufficient logging.

CS08 Cloud Bucket Config Review provides a simple web-based interface for reviewing simulated cloud bucket configurations and identifying potential security risks.

The application generates a security score and risk classification based on the selected security configuration.

## 🎯 Project Objectives

The project demonstrates how to:

- Identify common cloud bucket security misconfigurations
- Evaluate public access settings
- Review access control configurations
- Check encryption status
- Check object versioning
- Review access logging
- Generate a security score
- Classify configurations by risk level
- Recommend safer cloud security practices

## 🛡️ Security Checks

The application evaluates several important cloud security controls:

### Access Control
Reviews bucket permissions and access policies.

### Public Access
Checks whether bucket resources may be publicly accessible.

### Encryption
Checks whether stored objects are protected using encryption.

### Versioning
Checks whether object versioning is enabled.

### Logging
Checks whether access activity can be recorded and audited.

### Misconfiguration Detection
Combines the assessment results to identify potential security weaknesses.

## 📊 Security Scoring

The application generates a security score from:

**0 – 100**

A higher score indicates a stronger security configuration.

Example:

### Secure Configuration

Security Score:

**100/100 — LOW RISK**

Results:

- Access Control — PASS
- Public Access — PASS
- Encryption — PASS
- Versioning — PASS
- Logging — PASS
- Misconfiguration — PASS

### Insecure Configuration

Security Score:

**0/100 — HIGH RISK**

Example findings:

- Access Control — HIGH
- Public Access — HIGH
- Encryption — HIGH
- Versioning — MEDIUM
- Logging — MEDIUM
- Misconfiguration — Issues Found

## 💻 Technologies Used

- Python
- Flask
- HTML
- CSS
- Git
- GitHub
- Render

## 📂 Project Structure

```text
CS08-Cloud-Bucket-Config-Review/
│
├── scanner/
│   ├── app.py
│   └── templates/
│       └── index.html
│
├── .gitignore
├── render.yaml
├── requirements.txt
└── README.md

## 🚀 Live Demo

The application is deployed on Render:

https://cs08-cloud-bucket-review.onrender.com

> Note: The free Render instance may spin down after inactivity, so the first request may take several seconds to load.

## ⚙️ Running the Project Locally

Clone the repository:

```bash
git clone https://github.com/WILSONIKENNA/CS08-Cloud-Bucket-Config-Review.git

Enter the project directory:

cd CS08-Cloud-Bucket-Config-Review

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\Activate.ps1

Install the dependencies:

pip install -r requirements.txt

Run the application:

python scanner/app.py