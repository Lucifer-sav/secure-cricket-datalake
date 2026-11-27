import os
import io
import json
import csv
from datetime import datetime, timezone
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file, abort, jsonify
from werkzeug.utils import secure_filename

import storage
import mfa_utils

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "tejas-cricket-data-lake-secret-key-24ug00237")

STUDENT_INFO = {
    "name": "Tejas Krishna S M",
    "reg_no": "24UG00237",
    "course": "BCA, 5th Sem",
    "subject": "Cloud Computing",
    "assignment": "Assignment 16: Secure Cricket Statistics Data Lake"
}

# Identity Directory & Role Segregation
USERS = {
    "tejas_analyst": {
        "username": "tejas_analyst",
        "password": "CricketData@2026",
        "name": "Tejas Krishna S M",
        "role": "data_analyst",
        "role_title": "Data Analyst & Performance Engineer",
        "mfa_enabled": True,
        "mfa_secret": "JBSWY3DPEHPK3PXP",
        "avatar_color": "#2563eb",
        "description": "Authorized to ingest raw ball-by-ball match data, process scorecards, and generate tactical analytics reports."
    },
    "ravi_coach": {
        "username": "ravi_coach",
        "password": "CoachWin@2026",
        "name": "Ravi Shastri",
        "role": "coach",
        "role_title": "Head Coach & Tactical Strategist",
        "mfa_enabled": True,
        "mfa_secret": "KZXW6YTBOJUW4ZZK",
        "avatar_color": "#16a34a",
        "description": "Authorized to view match scorecards and download confidential team/player tactical reports. Ingestion restricted."
    },
    "fan_readonly": {
        "username": "fan_readonly",
        "password": "Viewer@2026",
        "name": "Cricket Enthusiast",
        "role": "readonly",
        "role_title": "General Spectator (Read-Only)",
        "mfa_enabled": False,
        "mfa_secret": "MFRGGZDFMY2TMOBX",
        "avatar_color": "#9333ea",
        "description": "Authorized to view public match scorecards. Uploads and confidential report downloads strictly prohibited."
    },
    "admin_sec": {
        "username": "admin_sec",
        "password": "AdminCloud@2026",
        "name": "Security Officer Tejas",
        "role": "admin",
        "role_title": "Cloud Security Administrator",
        "mfa_enabled": True,
        "mfa_secret": "ORSXG5BRGIZTINJX",
        "avatar_color": "#dc2626",
        "description": "Manages IAM role assignments, S3 encryption enforcement, and security audit monitoring."
    }
}

ALLOWED_EXTENSIONS = {"csv", "json"}

# In-memory security audit log
AUDIT_LOGS = [
    {
        "timestamp": "2026-11-27 10:30:15",
        "user": "system",
        "role": "system",
        "action": "DATA_LAKE_BOOTSTRAP",
        "resource": "arn:aws:s3:::tejas-cricket-data-lake-24ug00237",
        "status": "SUCCESS",
        "details": "Initialized S3 Data Lake with SSE-S3 encryption and seeded raw-matches/, scorecards/, and curated-reports/."
    }
]

def log_audit(action, resource, status, details=""):
    user = session.get("username", "anonymous")
    role = session.get("role", "unauthenticated")
    entry = {
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "user": user,
        "role": role,
        "action": action,
        "resource": resource,
        "status": status,
        "details": details
    }
    AUDIT_LOGS.insert(0, entry)
    if len(AUDIT_LOGS) > 200:
        AUDIT_LOGS.pop()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "username" not in session:
            flash("Please sign in with your credentials to access the data lake.", "warning")
            return redirect(url_for("login"))
        if session.get("mfa_required") and not session.get("mfa_verified"):
            flash("Multi-Factor Authentication (MFA) token verification required.", "info")
            return redirect(url_for("mfa_verify"))
        return f(*args, **kwargs)
    return decorated_function

def role_required(*allowed_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if "username" not in session:
                return redirect(url_for("login"))
            user_role = session.get("role")
            if user_role not in allowed_roles and user_role != "admin":
                log_audit("UNAUTHORIZED_ACCESS_ATTEMPT", request.path, "DENIED", f"User role '{user_role}' denied access. Required: {allowed_roles}")
                return render_template("access_denied.html", 
                                       required_roles=allowed_roles, 
                                       current_role=user_role,
                                       requested_resource=request.path), 403
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@app.context_processor
def inject_globals():
    return {
        "student": STUDENT_INFO,
        "current_user": USERS.get(session.get("username")),
        "now": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    }

@app.route("/")
def index():
    if "username" in session and session.get("mfa_verified"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        
        user = USERS.get(username)
        if user and user["password"] == password:
            session.clear()
            session["username"] = user["username"]
            session["name"] = user["name"]
            session["role"] = user["role"]
            session["role_title"] = user["role_title"]
            session["mfa_enabled"] = user["mfa_enabled"]
            
            if user["mfa_enabled"]:
                session["mfa_required"] = True
                session["mfa_verified"] = False
                log_audit("PRIMARY_AUTH_SUCCESS", "IAM_LOGIN", "SUCCESS", f"User {username} authenticated with password. Prompting for TOTP MFA.")
                flash("Primary authentication successful. Please enter your 6-digit TOTP code.", "info")
                return redirect(url_for("mfa_verify"))
            else:
                session["mfa_required"] = False
                session["mfa_verified"] = True
                log_audit("LOGIN_SUCCESS", "IAM_LOGIN", "SUCCESS", f"User {username} logged in without MFA (Read-only role).")
                flash(f"Welcome, {user['name']}! Signed in as {user['role_title']}.", "success")
                return redirect(url_for("dashboard"))
        else:
            log_audit("PRIMARY_AUTH_FAILURE", "IAM_LOGIN", "FAILURE", f"Invalid credentials attempt for username: {username}")
            flash("Invalid username or password. Please try again.", "danger")
            
    return render_template("login.html", users=USERS)

@app.route("/mfa-verify", methods=["GET", "POST"])
def mfa_verify():
    if "username" not in session:
        return redirect(url_for("login"))
    if not session.get("mfa_required"):
        return redirect(url_for("dashboard"))
        
    username = session["username"]
    user = USERS.get(username)
    secret = user["mfa_secret"]
    
    # Generate live token for helper/demo preview
    current_token = mfa_utils.get_totp(secret)
    
    if request.method == "POST":
        token = request.form.get("token", "").strip()
        if mfa_utils.verify_totp(secret, token, window=1):
            session["mfa_verified"] = True
            session["mfa_required"] = False
            log_audit("MFA_VERIFICATION_SUCCESS", "TOTP_TOKEN", "SUCCESS", f"User {username} successfully passed MFA challenge.")
            flash(f"MFA Verification Successful! Welcome {user['name']}.", "success")
            return redirect(url_for("dashboard"))
        else:
            log_audit("MFA_VERIFICATION_FAILURE", "TOTP_TOKEN", "DENIED", f"User {username} provided invalid TOTP token: {token}")
            flash("Invalid or expired 6-digit authentication token. Please check your authenticator app.", "danger")
            
    return render_template("mfa_verify.html", user=user, current_token=current_token)

@app.route("/mfa-setup")
@login_required
def mfa_setup():
    username = session["username"]
    user = USERS.get(username)
    secret = user["mfa_secret"]
    qr_svg = mfa_utils.get_qr_svg(secret, username)
    otp_uri = mfa_utils.get_otp_uri(secret, username)
    current_token = mfa_utils.get_totp(secret)
    return render_template("mfa_setup.html", user=user, secret=secret, qr_svg=qr_svg, otp_uri=otp_uri, current_token=current_token)

@app.route("/logout")
def logout():
    user = session.get("username", "Unknown")
    log_audit("LOGOUT", "SESSION", "SUCCESS", f"User {user} logged out.")
    session.clear()
    flash("You have been signed out successfully.", "info")
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    summary = storage.storage_service.get_summary()
    
    # Retrieve match scorecards
    scorecard_objs = storage.storage_service.list_objects(prefix="scorecards/")
    matches = []
    for obj in scorecard_objs:
        data_obj = storage.storage_service.get_object(obj["key"])
        if data_obj:
            try:
                card = json.loads(data_obj["content"].decode("utf-8"))
                matches.append(card)
            except Exception:
                pass
                
    # Retrieve curated reports
    report_objs = storage.storage_service.list_objects(prefix="curated-reports/")
    reports = []
    for r in report_objs:
        reports.append({
            "filename": os.path.basename(r["key"]),
            "key": r["key"],
            "size": f"{r['size']} bytes",
            "encryption": r["server_side_encryption"]
        })
        
    return render_template("dashboard.html", summary=summary, matches=matches, reports=reports)

@app.route("/matches")
@login_required
def matches_list():
    scorecard_objs = storage.storage_service.list_objects(prefix="scorecards/")
    matches = []
    for obj in scorecard_objs:
        data_obj = storage.storage_service.get_object(obj["key"])
        if data_obj:
            try:
                card = json.loads(data_obj["content"].decode("utf-8"))
                matches.append(card)
            except Exception:
                pass
    return render_template("matches.html", matches=matches)

@app.route("/matches/<match_id>")
@login_required
def match_detail(match_id):
    key = f"scorecards/{match_id}_scorecard.json"
    obj = storage.storage_service.get_object(key)
    if not obj:
        flash(f"Scorecard for match {match_id} not found in S3 Data Lake.", "warning")
        return redirect(url_for("matches_list"))
        
    card = json.loads(obj["content"].decode("utf-8"))
    log_audit("GET_SCORECARD", f"arn:aws:s3:::tejas-cricket-data-lake-24ug00237/{key}", "SUCCESS", f"Loaded scorecard for {match_id}")
    return render_template("match_detail.html", match=card, s3_key=key, encryption=obj["server_side_encryption"])

@app.route("/analytics")
@login_required
def analytics():
    # Gather analytics summary
    scorecard_objs = storage.storage_service.list_objects(prefix="scorecards/")
    all_batting = []
    all_bowling = []
    
    for obj in scorecard_objs:
        data_obj = storage.storage_service.get_object(obj["key"])
        if data_obj:
            try:
                card = json.loads(data_obj["content"].decode("utf-8"))
                for inn_name in ["first_innings", "second_innings"]:
                    inn = card.get(inn_name, {})
                    for b in inn.get("batting", []):
                        all_batting.append({**b, "match": card["title"], "team": inn.get("team")})
                    for bw in inn.get("bowling", []):
                        all_bowling.append({**bw, "match": card["title"], "team": inn.get("team")})
            except Exception:
                pass
                
    # Sort top run scorers and top wicket takers
    top_batters = sorted(all_batting, key=lambda x: x["runs"], reverse=True)[:5]
    top_bowlers = sorted(all_bowling, key=lambda x: (x["wickets"], -x["economy"]), reverse=True)[:5]
    
    return render_template("analytics.html", top_batters=top_batters, top_bowlers=top_bowlers)

@app.route("/upload", methods=["GET", "POST"])
@login_required
@role_required("data_analyst", "admin")
def upload():
    if request.method == "POST":
        zone = request.form.get("zone", "raw-matches")
        file = request.files.get("file")
        
        if not file or file.filename == "":
            flash("Please choose a valid file to upload.", "warning")
            return redirect(url_for("upload"))
            
        filename = secure_filename(file.filename)
        ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
        if ext not in ALLOWED_EXTENSIONS:
            flash(f"Invalid file extension '.{ext}'. Only CSV and JSON datasets are allowed.", "danger")
            return redirect(url_for("upload"))
            
        key = f"{zone}/{filename}"
        content = file.read()
        ctype = "application/json" if ext == "json" else "text/csv"
        
        # Enforce SSE-S3 AES-256 encryption on upload
        storage.storage_service.put_object(key, content, content_type=ctype, sse="AES256")
        log_audit("PUT_OBJECT", f"arn:aws:s3:::tejas-cricket-data-lake-24ug00237/{key}", "SUCCESS", f"Uploaded {len(content)} bytes with SSE-S3 AES256.")
        flash(f"Successfully uploaded '{filename}' to S3 partition '{zone}/' with AES-256 encryption at rest!", "success")
        return redirect(url_for("dashboard"))
        
    return render_template("upload.html")

@app.route("/reports")
@login_required
def reports():
    report_objs = storage.storage_service.list_objects(prefix="curated-reports/")
    reports = []
    for r in report_objs:
        reports.append({
            "filename": os.path.basename(r["key"]),
            "key": r["key"],
            "size": f"{r['size']} bytes",
            "last_modified": r["last_modified"],
            "encryption": r["server_side_encryption"]
        })
    return render_template("reports.html", reports=reports)

@app.route("/download-report/<filename>")
@login_required
def download_report(filename):
    user_role = session.get("role")
    
    # RBAC Enforcement: Read-only users CANNOT download confidential strategy reports
    if user_role == "readonly":
        log_audit("UNAUTHORIZED_REPORT_DOWNLOAD", f"curated-reports/{filename}", "DENIED", "ReadOnly role blocked by IAM policy from downloading curated analytics.")
        return render_template("access_denied.html", 
                               required_roles=["coach", "data_analyst", "admin"], 
                               current_role=user_role,
                               requested_resource=f"curated-reports/{filename}"), 403
                               
    key = f"curated-reports/{filename}"
    obj = storage.storage_service.get_object(key)
    if not obj:
        flash(f"Report '{filename}' not found in data lake.", "warning")
        return redirect(url_for("reports"))
        
    log_audit("DOWNLOAD_REPORT", f"arn:aws:s3:::tejas-cricket-data-lake-24ug00237/{key}", "SUCCESS", f"Downloaded report {filename}")
    return send_file(
        io.BytesIO(obj["content"]),
        mimetype=obj["content_type"],
        as_attachment=True,
        download_name=filename
    )

@app.route("/iam-policies")
@login_required
def iam_policies():
    base_iam_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "iam_policies")
    policies = {}
    for fname in ["data_analyst_policy.json", "coach_policy.json", "readonly_policy.json", "s3_data_lake_bucket_policy.json"]:
        fpath = os.path.join(base_iam_dir, fname)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as f:
                policies[fname] = f.read()
                
    return render_template("iam_policies.html", policies=policies)

@app.route("/audit-logs")
@login_required
@role_required("admin", "data_analyst")
def audit_logs():
    return render_template("audit_logs.html", logs=AUDIT_LOGS)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5050))
    print(f"🚀 Starting Cricket Data Lake Portal on http://127.0.0.1:{port}")
    app.run(host="0.0.0.0", port=port, debug=True)
