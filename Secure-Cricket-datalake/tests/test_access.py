import unittest
import io
import json
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import mfa_utils
import app as application

class TestAccessAndSecurity(unittest.TestCase):
    def setUp(self):
        application.app.config["TESTING"] = True
        application.app.config["SECRET_KEY"] = "test-secret-key-24ug00237"
        self.client = application.app.test_client()

    def test_01_unauthenticated_redirect(self):
        """TC-01: Verify that unauthenticated requests to protected endpoints redirect to login."""
        res = self.client.get("/dashboard", follow_redirects=False)
        self.assertEqual(res.status_code, 302)
        self.assertIn("/login", res.headers["Location"])

    def test_02_primary_authentication_prompts_mfa(self):
        """TC-02: Verify that primary password authentication for Data Analyst prompts for MFA."""
        res = self.client.post("/login", data={
            "username": "tejas_analyst",
            "password": "CricketData@2026"
        }, follow_redirects=False)
        self.assertEqual(res.status_code, 302)
        self.assertIn("/mfa-verify", res.headers["Location"])

    def test_03_mfa_verification_success(self):
        """TC-03: Verify that submitting valid TOTP completes login and grants access to Dashboard."""
        self.client.post("/login", data={
            "username": "tejas_analyst",
            "password": "CricketData@2026"
        })
        secret = application.USERS["tejas_analyst"]["mfa_secret"]
        valid_token = mfa_utils.get_totp(secret)
        res = self.client.post("/mfa-verify", data={"token": valid_token}, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Sports Analytics & Lakehouse Overview", res.data)
        self.assertIn(b"Tejas Krishna S M", res.data)

    def test_04_mfa_verification_invalid_token(self):
        """TC-04: Verify that submitting an invalid TOTP token is rejected."""
        self.client.post("/login", data={
            "username": "tejas_analyst",
            "password": "CricketData@2026"
        })
        res = self.client.post("/mfa-verify", data={"token": "999999"}, follow_redirects=True)
        self.assertIn(b"Invalid or expired 6-digit authentication token", res.data)

    def test_05_data_analyst_can_upload_and_download(self):
        """TC-05: Verify that Data Analyst can upload datasets and download curated reports."""
        self.client.post("/login", data={"username": "tejas_analyst", "password": "CricketData@2026"})
        token = mfa_utils.get_totp(application.USERS["tejas_analyst"]["mfa_secret"])
        self.client.post("/mfa-verify", data={"token": token})
        
        # Check upload page
        res_upload = self.client.get("/upload")
        self.assertEqual(res_upload.status_code, 200)
        self.assertIn(b"Ingest Cricket Match Dataset", res_upload.data)
        
        # Perform upload
        dummy_csv = io.BytesIO(b"match_id,over,ball,runs\nCRIC-01,1,1,4\n")
        res_post = self.client.post("/upload", data={
            "zone": "raw-matches",
            "file": (dummy_csv, "test_match_ingest.csv")
        }, follow_redirects=True)
        self.assertEqual(res_post.status_code, 200)
        self.assertIn(b"Successfully uploaded", res_post.data)
        
        # Download curated report
        res_dl = self.client.get("/download-report/T20_Powerplay_Strike_Rate_Analysis_2026.csv")
        self.assertEqual(res_dl.status_code, 200)
        self.assertIn(b"powerplay_strike_rate", res_dl.data)

    def test_06_coach_can_download_but_cannot_upload(self):
        """TC-06: Verify RBAC: Coach can download tactical reports, but CANNOT upload datasets (403 Forbidden)."""
        self.client.post("/login", data={"username": "ravi_coach", "password": "CoachWin@2026"})
        token = mfa_utils.get_totp(application.USERS["ravi_coach"]["mfa_secret"])
        self.client.post("/mfa-verify", data={"token": token})
        
        # Coach accessing upload endpoint -> 403 Forbidden
        res_upload = self.client.get("/upload")
        self.assertEqual(res_upload.status_code, 403)
        self.assertIn(b"IAM Security Policy Enforcement", res_upload.data)
        self.assertIn(b"HTTP 403: Forbidden", res_upload.data)
        
        # Coach downloading report -> Allowed (200 OK)
        res_dl = self.client.get("/download-report/Death_Overs_Bowling_Economy_Report_2026.csv")
        self.assertEqual(res_dl.status_code, 200)
        self.assertIn(b"death_economy_rate", res_dl.data)

    def test_07_readonly_user_cannot_upload_or_download_reports(self):
        """TC-07: Verify RBAC: Read-Only user has no upload and no download permissions for curated reports."""
        self.client.post("/login", data={"username": "fan_readonly", "password": "Viewer@2026"}, follow_redirects=True)
        
        # Can view match list (200 OK)
        res_matches = self.client.get("/matches")
        self.assertEqual(res_matches.status_code, 200)
        self.assertIn(b"Match Datasets & Scorecards", res_matches.data)
        
        # Attempting to upload -> 403 Forbidden
        res_upload = self.client.get("/upload")
        self.assertEqual(res_upload.status_code, 403)
        
        # Attempting to download confidential report -> 403 Forbidden
        res_dl = self.client.get("/download-report/T20_Powerplay_Strike_Rate_Analysis_2026.csv")
        self.assertEqual(res_dl.status_code, 403)
        self.assertIn(b"IAM Security Policy Enforcement", res_dl.data)

if __name__ == "__main__":
    unittest.main()
