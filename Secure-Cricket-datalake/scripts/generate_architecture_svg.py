import os

OUTPUT_SVG = "/Users/vinayam/.gemini/antigravity/scratch/secure-cricket-statistics-data-lake/images/architecture_diagram.svg"
DOCS_SVG = "/Users/vinayam/.gemini/antigravity/scratch/secure-cricket-statistics-data-lake/docs/architecture_diagram.svg"

svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120" />
      <stop offset="100%" stop-color="#0f172a" />
    </linearGradient>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1e293b" />
      <stop offset="100%" stop-color="#0f172a" />
    </linearGradient>
    <linearGradient id="emeraldGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#059669" />
      <stop offset="100%" stop-color="#047857" />
    </linearGradient>
    <linearGradient id="blueGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2563eb" />
      <stop offset="100%" stop-color="#1d4ed8" />
    </linearGradient>
    <linearGradient id="purpleGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c3aed" />
      <stop offset="100%" stop-color="#6d28d9" />
    </linearGradient>
    <linearGradient id="amberGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#d97706" />
      <stop offset="100%" stop-color="#b45309" />
    </linearGradient>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="8" stdDeviation="6" flood-color="#000000" flood-opacity="0.5" />
    </filter>
  </defs>

  <!-- Background Canvas -->
  <rect width="1000" height="620" fill="url(#bgGrad)" rx="16" />
  <rect x="15" y="15" width="970" height="590" fill="none" stroke="#334155" stroke-width="1.5" stroke-dasharray="4,4" rx="12" />

  <!-- Title Header Block -->
  <text x="500" y="48" font-family="'Helvetica Neue', Arial, sans-serif" font-size="20" font-weight="bold" fill="#ffffff" text-anchor="middle" letter-spacing="0.5">
    SECURE CRICKET STATISTICS DATA LAKE ARCHITECTURE
  </text>
  <text x="500" y="72" font-family="'Helvetica Neue', Arial, sans-serif" font-size="12" fill="#34d399" text-anchor="middle" font-weight="500">
    Assignment 16 | Student: Tejas Krishna S M (24UG00237) | Cloud Computing Lab (BCA 5th Sem)
  </text>

  <!-- ==================== TIER 1: CLIENTS & PERSONAS ==================== -->
  <rect x="40" y="105" width="230" height="475" fill="url(#cardGrad)" rx="10" stroke="#334155" stroke-width="1.5" filter="url(#shadow)" />
  <rect x="40" y="105" width="230" height="38" fill="#1e293b" rx="10" />
  <text x="155" y="129" font-family="Arial" font-size="13" font-weight="bold" fill="#94a3b8" text-anchor="middle">
    1. STAKEHOLDERS & ROLES
  </text>

  <!-- Persona 1: Data Analyst -->
  <rect x="55" y="158" width="200" height="92" fill="#0f172a" rx="8" stroke="#2563eb" stroke-width="1.5" />
  <circle cx="80" cy="188" r="14" fill="#1d4ed8" />
  <text x="80" y="193" font-family="Arial" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">DA</text>
  <text x="105" y="180" font-family="Arial" font-size="13" font-weight="bold" fill="#ffffff">Data Analyst</text>
  <text x="105" y="196" font-family="Arial" font-size="10" fill="#60a5fa">Tejas Krishna S M</text>
  <text x="65" y="222" font-family="Arial" font-size="10" fill="#94a3b8">Ingests raw datasets, full access</text>
  <text x="65" y="238" font-family="Arial" font-size="9" font-weight="bold" fill="#34d399">✓ 2FA TOTP Enforced</text>

  <!-- Persona 2: Coach -->
  <rect x="55" y="265" width="200" height="92" fill="#0f172a" rx="8" stroke="#059669" stroke-width="1.5" />
  <circle cx="80" cy="295" r="14" fill="#047857" />
  <text x="80" y="300" font-family="Arial" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">CH</text>
  <text x="105" y="287" font-family="Arial" font-size="13" font-weight="bold" fill="#ffffff">Head Coach</text>
  <text x="105" y="303" font-family="Arial" font-size="10" fill="#34d399">Ravi Shastri</text>
  <text x="65" y="329" font-family="Arial" font-size="10" fill="#94a3b8">Views scorecards, tactical reports</text>
  <text x="65" y="345" font-family="Arial" font-size="9" font-weight="bold" fill="#34d399">✓ 2FA TOTP Enforced</text>

  <!-- Persona 3: Read-Only Spectator -->
  <rect x="55" y="372" width="200" height="92" fill="#0f172a" rx="8" stroke="#7c3aed" stroke-width="1.5" />
  <circle cx="80" cy="402" r="14" fill="#6d28d9" />
  <text x="80" y="407" font-family="Arial" font-size="12" font-weight="bold" fill="#ffffff" text-anchor="middle">RO</text>
  <text x="105" y="394" font-family="Arial" font-size="13" font-weight="bold" fill="#ffffff">Spectator (Public)</text>
  <text x="105" y="410" font-family="Arial" font-size="10" fill="#c084fc">Read-Only Viewer</text>
  <text x="65" y="436" font-family="Arial" font-size="10" fill="#94a3b8">View scorecards only</text>
  <text x="65" y="452" font-family="Arial" font-size="9" font-weight="bold" fill="#f87171">✗ Uploads / Reports Denied</text>

  <!-- Security Protocol Box -->
  <rect x="55" y="480" width="200" height="85" fill="#1e293b" rx="8" stroke="#475569" stroke-width="1" />
  <text x="65" y="500" font-family="Arial" font-size="10" font-weight="bold" fill="#f1f5f9">Client Security Specs:</text>
  <text x="65" y="518" font-family="Arial" font-size="9.5" fill="#94a3b8">• Protocol: HTTPS / TLS 1.3</text>
  <text x="65" y="534" font-family="Arial" font-size="9.5" fill="#94a3b8">• RFC 6238 TOTP (30s Step)</text>
  <text x="65" y="550" font-family="Arial" font-size="9.5" fill="#94a3b8">• RBAC Session Validation</text>


  <!-- ==================== TIER 2: COMPUTE & APPLICATION LAYER ==================== -->
  <rect x="360" y="105" width="270" height="475" fill="url(#cardGrad)" rx="10" stroke="#334155" stroke-width="1.5" filter="url(#shadow)" />
  <rect x="360" y="105" width="270" height="38" fill="#1e293b" rx="10" />
  <text x="495" y="129" font-family="Arial" font-size="13" font-weight="bold" fill="#94a3b8" text-anchor="middle">
    2. VIRTUAL MACHINE & COMPUTE
  </text>

  <!-- EC2 Instance Box -->
  <rect x="375" y="155" width="240" height="185" fill="#0f172a" rx="8" stroke="#38bdf8" stroke-width="1.5" />
  <rect x="375" y="155" width="240" height="28" fill="#0369a1" rx="8" />
  <text x="495" y="174" font-family="Arial" font-size="11" font-weight="bold" fill="#ffffff" text-anchor="middle">
    AWS EC2 Virtual Machine (Linux)
  </text>
  
  <text x="390" y="202" font-family="Arial" font-size="10" font-weight="bold" fill="#38bdf8">Flask WSGI Application Engine:</text>
  <text x="400" y="220" font-family="Arial" font-size="9.5" fill="#cbd5e1">‣ app.py (Route Controller & RBAC)</text>
  <text x="400" y="238" font-family="Arial" font-size="9.5" fill="#cbd5e1">‣ storage.py (boto3 S3 Service Client)</text>
  <text x="400" y="256" font-family="Arial" font-size="9.5" fill="#cbd5e1">‣ mfa_utils.py (RFC 6238 TOTP Auth)</text>
  <text x="400" y="274" font-family="Arial" font-size="9.5" fill="#cbd5e1">‣ qr_generator.py (Dynamic SVG QR)</text>
  <text x="390" y="298" font-family="Arial" font-size="9.5" font-weight="bold" fill="#34d399">IAM Instance Role Attached</text>
  <text x="390" y="316" font-family="Arial" font-size="9" fill="#94a3b8">Credentials via AWS STS Metadata API</text>

  <!-- IAM Policy Engine & Enforcement -->
  <rect x="375" y="355" width="240" height="120" fill="#0f172a" rx="8" stroke="#f59e0b" stroke-width="1.5" />
  <rect x="375" y="355" width="240" height="28" fill="#b45309" rx="8" />
  <text x="495" y="374" font-family="Arial" font-size="11" font-weight="bold" fill="#ffffff" text-anchor="middle">
    IAM Security Policy Evaluator
  </text>
  <text x="390" y="402" font-family="Arial" font-size="9.5" fill="#e2e8f0">• Least-Privilege Prefix Segmentation</text>
  <text x="390" y="420" font-family="Arial" font-size="9.5" fill="#e2e8f0">• aws:MultiFactorAuthPresent condition</text>
  <text x="390" y="438" font-family="Arial" font-size="9.5" fill="#e2e8f0">• Explicit Deny on unauthorized writes</text>
  <text x="390" y="456" font-family="Arial" font-size="9.5" fill="#e2e8f0">• Mandatory SSE-S3 AES-256 validation</text>

  <!-- Security Audit Logger Box -->
  <rect x="375" y="490" width="240" height="75" fill="#1e293b" rx="8" stroke="#475569" stroke-width="1" />
  <text x="390" y="512" font-family="Arial" font-size="10" font-weight="bold" fill="#f1f5f9">Real-Time Audit Surveillance:</text>
  <text x="390" y="530" font-family="Arial" font-size="9" fill="#94a3b8">• Every PutObject / GetObject recorded</text>
  <text x="390" y="546" font-family="Arial" font-size="9" fill="#94a3b8">• Unauthorized attempts logged as DENIED</text>


  <!-- ==================== TIER 3: S3 OBJECT STORAGE DATA LAKE ==================== -->
  <rect x="710" y="105" width="250" height="475" fill="url(#cardGrad)" rx="10" stroke="#334155" stroke-width="1.5" filter="url(#shadow)" />
  <rect x="710" y="105" width="250" height="38" fill="#1e293b" rx="10" />
  <text x="835" y="129" font-family="Arial" font-size="13" font-weight="bold" fill="#94a3b8" text-anchor="middle">
    3. AMAZON S3 DATA LAKE
  </text>

  <!-- S3 Bucket Header Block -->
  <rect x="725" y="155" width="220" height="60" fill="#064e3b" rx="8" stroke="#10b981" stroke-width="1.5" />
  <text x="835" y="176" font-family="Arial" font-size="11" font-weight="bold" fill="#ffffff" text-anchor="middle">Bucket: tejas-cricket-data-lake</text>
  <text x="835" y="193" font-family="Arial" font-size="9.5" font-mono fill="#a7f3d0" text-anchor="middle">us-east-1 | SSE-S3 AES-256</text>
  <text x="835" y="207" font-family="Arial" font-size="8.5" fill="#ffffff" text-anchor="middle">Reg No: 24UG00237</text>

  <!-- Partition 1: raw-matches/ -->
  <rect x="725" y="228" width="220" height="85" fill="#0f172a" rx="8" stroke="#3b82f6" stroke-width="1.5" />
  <text x="740" y="248" font-family="Arial" font-size="11" font-weight="bold" fill="#60a5fa">📁 raw-matches/</text>
  <text x="740" y="266" font-family="Arial" font-size="9" fill="#94a3b8">• Ball-by-ball delivery datasets</text>
  <text x="740" y="280" font-family="Arial" font-size="9" fill="#94a3b8">• Formats: CSV / JSON</text>
  <text x="740" y="296" font-family="Arial" font-size="8.5" font-weight="bold" fill="#3b82f6">Access: Data Analyst ONLY (MFA)</text>

  <!-- Partition 2: scorecards/ -->
  <rect x="725" y="325" width="220" height="85" fill="#0f172a" rx="8" stroke="#10b981" stroke-width="1.5" />
  <text x="740" y="345" font-family="Arial" font-size="11" font-weight="bold" fill="#34d399">📁 scorecards/</text>
  <text x="740" y="363" font-family="Arial" font-size="9" fill="#94a3b8">• Innings 1 &amp; 2 match cards</text>
  <text x="740" y="377" font-family="Arial" font-size="9" fill="#94a3b8">• Batting &amp; bowling performance</text>
  <text x="740" y="393" font-family="Arial" font-size="8.5" font-weight="bold" fill="#34d399">Access: Public / Coach / Analyst</text>

  <!-- Partition 3: curated-reports/ -->
  <rect x="725" y="422" width="220" height="85" fill="#0f172a" rx="8" stroke="#a855f7" stroke-width="1.5" />
  <text x="740" y="442" font-family="Arial" font-size="11" font-weight="bold" fill="#c084fc">📁 curated-reports/</text>
  <text x="740" y="460" font-family="Arial" font-size="9" fill="#94a3b8">• Powerplay strike rate analysis</text>
  <text x="740" y="474" font-family="Arial" font-size="9" fill="#94a3b8">• Death overs bowling metrics</text>
  <text x="740" y="490" font-family="Arial" font-size="8.5" font-weight="bold" fill="#c084fc">Access: Coach &amp; Analyst ONLY</text>

  <!-- Bucket Policy Enforcement Banner -->
  <rect x="725" y="520" width="220" height="50" fill="#1e293b" rx="6" stroke="#e11d48" stroke-width="1" />
  <text x="835" y="538" font-family="Arial" font-size="9" font-weight="bold" fill="#fda4af" text-anchor="middle">S3 Bucket Policy Enforced:</text>
  <text x="835" y="554" font-family="Arial" font-size="8.5" fill="#cbd5e1" text-anchor="middle">Deny if aws:SecureTransport == false</text>


  <!-- ==================== FLOW ARROWS & DATA PATHS ==================== -->
  <!-- Client to App (HTTPS + MFA) -->
  <path d="M 270 240 L 360 240" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrow)" fill="none" />
  <circle cx="315" cy="240" r="14" fill="#065f46" stroke="#34d399" />
  <text x="315" y="244" font-family="Arial" font-size="8" font-weight="bold" fill="#ffffff" text-anchor="middle">HTTPS</text>

  <!-- App to S3 (boto3 IAM authenticated SSE-S3) -->
  <path d="M 630 240 L 710 240" stroke="#38bdf8" stroke-width="2.5" fill="none" />
  <circle cx="670" cy="240" r="14" fill="#0369a1" stroke="#38bdf8" />
  <text x="670" y="244" font-family="Arial" font-size="8" font-weight="bold" fill="#ffffff" text-anchor="middle">boto3</text>

  <!-- App to S3 PutObject -->
  <path d="M 630 380 L 710 380" stroke="#a855f7" stroke-width="2.5" fill="none" />
  <circle cx="670" cy="380" r="14" fill="#6d28d9" stroke="#a855f7" />
  <text x="670" y="384" font-family="Arial" font-size="8" font-weight="bold" fill="#ffffff" text-anchor="middle">RBAC</text>

</svg>
"""

with open(OUTPUT_SVG, "w", encoding="utf-8") as f:
    f.write(svg_content)

with open(DOCS_SVG, "w", encoding="utf-8") as f:
    f.write(svg_content)

print(f"Generated architecture SVG diagram at: {OUTPUT_SVG}")
