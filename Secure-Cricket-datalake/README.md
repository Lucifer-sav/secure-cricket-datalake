# Secure Cricket Statistics Data Lake

**Cloud Computing Laboratory Project — Assignment 16**  
**Student:** Tejas Krishna S M (`24UG00237`)  
**Course:** BCA, 5th Sem  
**Domain:** Sports Analytics  
**Cloud Components:** AWS EC2 (VM) + Amazon S3 Object Storage + IAM Roles & Policies + TOTP MFA  

---

## Quick Start (How to Run the Project)

### 1. Navigate to Project Directory:
```bash
cd /Users/vinayam/.gemini/antigravity/scratch/secure-cricket-statistics-data-lake
```

### 2. Activate Virtual Environment:
```bash
source venv/bin/activate
```

### 3. Run the Application:
```bash
python3 app.py
```
Open your browser and navigate to: **`http://localhost:5000`**

---

## Evaluation Credentials & Test Personas

| Role | Username | Password | MFA Status | Allowed Capabilities |
| :--- | :--- | :--- | :--- | :--- |
| **Data Analyst** | `tejas_analyst` | `CricketData@2026` | Mandatory (TOTP) | Upload match datasets, view scorecards, download analytics |
| **Team Coach** | `ravi_coach` | `CoachWin@2026` | Mandatory (TOTP) | View scorecards, download tactical reports (Uploads locked) |
| **Read-Only** | `fan_readonly` | `Viewer@2026` | Disabled | Browse public match scorecards (Uploads & Reports locked) |
| **Security Admin**| `admin_sec` | `AdminCloud@2026` | Mandatory (TOTP) | Cloud security audit trail, IAM policy monitoring |

> **Evaluator Tip:** The login page includes quick-select buttons that pre-fill credentials for each persona. On the MFA verification page, a live 30-second token is displayed alongside an **"Auto-Fill"** button for fast evaluation! You can also scan the QR code using Google Authenticator or Apple Passwords.

---

## Running Automated Security & Access Tests

Execute the automated RBAC and MFA test suite:
```bash
python3 tests/test_access.py
```
Expected output:
```text
.......
----------------------------------------------------------------------
Ran 7 tests in 0.056s

OK
```

---

## Deliverables & Documentation

- **Project Report (PDF):** `Secure_Cricket_Statistics_Data_Lake_Report.pdf`
- **Architecture Diagram:** `images/architecture_diagram.svg`
- **IAM Policies:** `iam_policies/` (`data_analyst_policy.json`, `coach_policy.json`, `readonly_policy.json`, `s3_data_lake_bucket_policy.json`)
- **Sample Datasets:** `data/` (`raw_matches/`, `scorecards/`, `curated_reports/`)
