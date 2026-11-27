# Secure Cricket Statistics Data Lake
## Cloud Computing Laboratory Project Report — Assignment 16

**Student Name:** Tejas Krishna S M  
**Register / USN:** 24UG00237  
**Course & Semester:** BCA, 5th Semester  
**Subject:** Cloud Computing  
**Application Domain:** Sports Analytics & Lakehouse Engineering  
**Cloud Components:** AWS EC2 (VM) + Amazon S3 Data Lake + IAM Roles & Policies + RFC 6238 TOTP MFA  
**Academic Year:** 2026  

---

## 1. Executive Summary & Objective

In high-performance professional cricket, performance directors, tactical strategists, and performance analysts demand granular access to ball-by-ball delivery telemetry, structured scorecard registries, and predictive tactical models. However, storing and distributing sports data introduces severe security risks: proprietary coaching strategy reports must remain confidential from competitors and the public, while raw match event feeds must remain tamper-proof.

The primary objective of **Assignment 16: Secure Cricket Statistics Data Lake** is to develop a cloud-native sports analytics repository leveraging **Amazon S3 Object Storage** and a **Cloud Virtual Machine (EC2)** protected by **Role-Based Access Control (RBAC)** and **Two-Factor Authentication (MFA)**.

### Core Deliverables Achieved:
1. **Data Lake Architecture Diagram:** Visual blueprint linking clients, EC2 WSGI compute, and partitioned S3 buckets.
2. **Sample Cricket Datasets:** Ball-by-ball delivery datasets (CSV/JSON) and structured match scorecards (IND vs AUS T20, CSK vs MI IPL Final).
3. **Analytics Dashboard:** Modern web UI with run rate trends, player leaderboards, and S3 partition monitors.
4. **IAM Roles & Permissions Table:** Least-privilege JSON security policies for Data Analyst, Coach, and Read-Only roles.
5. **MFA Configuration:** RFC 6238 Time-based One-Time Password (TOTP) authenticator verification with QR code generation.
6. **Access Testing Report:** Automated test suite validating access segregation, upload restrictions, and error handling.
7. **Source Code:** Modular Python/Flask application with `boto3` S3 integration, dual-mode storage engine, and zero-dependency crypto.
8. **Demo Guide:** Step-by-step local and cloud run instructions.
9. **Project Report Documentation:** Submission-grade PDF and Markdown documentation.

---

## 2. Cloud Architecture & Storage Partitioning

The architecture follows a decoupled cloud lakehouse paradigm:

```
[ Web Clients / Browsers ]
       │  (HTTPS / TLS 1.3)
       ▼
[ AWS EC2 Virtual Machine ]
  ├── Flask WSGI Engine (app.py)
  ├── Dual-Mode S3 Connector (storage.py)
  ├── RFC 6238 TOTP Authenticator (mfa_utils.py)
  └── Dynamic SVG QR Generator (qr_generator.py)
       │  (boto3 SDK / IAM Credentials)
       ▼
[ Amazon S3 Data Lake: tejas-cricket-data-lake-24ug00237 ]
  ├── 📁 raw-matches/       (Ball-by-ball match CSV/JSON files)
  ├── 📁 scorecards/        (Processed match scorecard JSONs)
  └── 📁 curated-reports/   (Powerplay & death overs analytics)
```

### Storage Partitioning Schema
- **`raw-matches/`:** Ingestion point for raw ball-by-ball telemetry (`IND_vs_AUS_T20_2026_ball_by_ball.csv`, `IPL_Final_CSK_vs_MI_2026_ball_by_ball.csv`). Access is strictly restricted to Data Analysts.
- **`scorecards/`:** Processed, structured innings documents capturing individual batting figures (runs, balls, 4s, 6s, strike rate) and bowling figures (overs, maidens, runs, wickets, economy). Available to Analysts, Coaches, and Spectators.
- **`curated-reports/`:** Pre-aggregated tactical documents (`T20_Powerplay_Strike_Rate_Analysis_2026.csv`, `Death_Overs_Bowling_Economy_Report_2026.csv`). Access restricted to Coaches and Analysts.

---

## 3. Identity and Access Management (IAM) & RBAC Segregation

Permissions are partitioned across three primary operational roles:

| IAM Role | Persona | Permissions & S3 Prefix Access | MFA Required | Allowed Actions | Denied Actions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`data_analyst`** | Tejas Krishna S M | `raw-matches/*`<br>`scorecards/*`<br>`curated-reports/*` | **Yes (TOTP)** | `s3:PutObject`<br>`s3:GetObject`<br>`s3:ListBucket` | `s3:DeleteBucket` |
| **`coach`** | Ravi Shastri | `scorecards/*`<br>`curated-reports/*` | **Yes (TOTP)** | `s3:GetObject`<br>`s3:ListBucket` | `s3:PutObject`<br>`s3:DeleteObject`<br>`raw-matches/*` |
| **`readonly`** | Public Viewer | `scorecards/*` | No | `s3:GetObject` (scorecards) | `s3:PutObject`<br>`curated-reports/*`<br>`raw-matches/*` |

---

## 4. Multi-Factor Authentication (MFA) Implementation

Privileged roles enforce 2-Factor Authentication via standard RFC 6238 TOTP:
- **Algorithm:** HMAC-SHA1
- **Time Step (\(X\)):** 30 seconds
- **Code Length:** 6 digits
- **Window Tolerance:** \(\pm 1\) interval (30 seconds drift allowance)
- **Secret Storage:** 16-character Base32 encoded key

---

## 5. Security Testing & Access Verification Matrix

The test suite (`tests/test_access.py`) validates access control rules:

| Test ID | Test Scenario | Action Tested | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Unauthenticated Route Guard | Request `GET /dashboard` | Redirect 302 to `/login` | **PASSED** |
| **TC-02** | Primary Password Authentication | Valid credentials for `tejas_analyst` | Redirect 302 to `/mfa-verify` | **PASSED** |
| **TC-03** | MFA Token Validation | Submit valid 6-digit TOTP | HTTP 200 Dashboard Access Granted | **PASSED** |
| **TC-04** | Invalid MFA Rejection | Submit invalid token `999999` | Flash error, Session Unverified | **PASSED** |
| **TC-05** | Data Analyst Upload & Download | Ingest CSV to `raw-matches/` | HTTP 200 with SSE-S3 AES-256 | **PASSED** |
| **TC-06** | Coach Write Restriction | Coach attempts `POST /upload` | **HTTP 403 Forbidden** | **PASSED** |
| **TC-07** | Read-Only Confidentiality | Read-only attempts report download | **HTTP 403 Forbidden** | **PASSED** |

---

## 6. Project Artifacts & Files

```
secure-cricket-statistics-data-lake/
├── app.py                                          # Main Flask Web Application
├── storage.py                                      # S3 Dual-Mode Data Lake Service
├── mfa_utils.py                                    # RFC 6238 TOTP & Verification Engine
├── qr_generator.py                                 # Pure-Python SVG QR Generator
├── requirements.txt                                # Dependencies
├── PROJECT_REPORT.md                               # Academic Project Report (Markdown)
├── Secure_Cricket_Statistics_Data_Lake_Report.pdf  # Publication-grade PDF Report
├── report.html                                     # Full HTML Report Source
├── data/
│   ├── raw_matches/                                # Ball-by-ball delivery datasets
│   ├── scorecards/                                 # Match scorecard JSONs
│   └── curated_reports/                            # Tactical analytics CSV reports
├── iam_policies/                                   # Production AWS IAM JSON Policies
│   ├── data_analyst_policy.json
│   ├── coach_policy.json
│   ├── readonly_policy.json
│   └── s3_data_lake_bucket_policy.json
├── images/                                         # Architecture diagram and screenshots
│   ├── architecture_diagram.svg
│   ├── dashboard_interface.jpg
│   ├── login_interface.jpg
│   ├── mfa_interface.jpg
│   └── s3_console.jpg
├── templates/                                      # Responsive Tailwind CSS UI
└── tests/
    └── test_access.py                              # Automated Regression & RBAC Test Suite
```

---

## 7. Conclusion

The **Secure Cricket Statistics Data Lake** fulfills all project specifications for **Assignment 16**. By implementing tiered S3 storage partitioning, least-privilege IAM policies, RFC 6238 TOTP multi-factor authentication, and AES-256 server-side encryption, the platform delivers an enterprise-grade cloud analytics repository tailored for sports data engineering.
