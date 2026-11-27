import base64
import hmac
import hashlib
import struct
import time
import os
import urllib.parse
from qr_generator import generate_qr_svg

def generate_secret() -> str:
    """Generates a random 16-character RFC 3548 Base32 secret key."""
    random_bytes = os.urandom(10)
    return base64.b32encode(random_bytes).decode("utf-8").replace("=", "")

def get_totp(secret: str, intervals_no: int = None, time_step: int = 30) -> str:
    """
    Computes an RFC 6238 TOTP 6-digit numeric token for the given Base32 secret.
    Compatible with Google Authenticator, Microsoft Authenticator, and Authy.
    """
    if intervals_no is None:
        intervals_no = int(time.time()) // time_step
    
    # Pad secret if necessary
    secret_clean = secret.strip().upper().replace(" ", "")
    padding = "=" * ((8 - len(secret_clean) % 8) % 8)
    key = base64.b32decode(secret_clean + padding, casefold=True)
    
    # 8-byte big-endian integer
    msg = struct.pack(">Q", intervals_no)
    h = hmac.new(key, msg, hashlib.sha1).digest()
    
    # Dynamic truncation
    offset = h[19] & 0x0F
    code = (struct.unpack(">I", h[offset:offset+4])[0] & 0x7FFFFFFF) % 1000000
    return f"{code:06d}"

def verify_totp(secret: str, token: str, window: int = 1, time_step: int = 30) -> bool:
    """
    Validates a 6-digit TOTP token within an acceptable clock drift window (+/- 30s).
    """
    if not token or not secret:
        return False
    token_str = str(token).strip()
    current_interval = int(time.time()) // time_step
    for offset in range(-window, window + 1):
        if get_totp(secret, current_interval + offset, time_step) == token_str:
            return True
    return False

def get_otp_uri(secret: str, username: str, issuer: str = "CricketDataLake") -> str:
    """Generates standard otpauth URI."""
    label = f"{issuer}:{username}"
    return f"otpauth://totp/{urllib.parse.quote(label)}?secret={secret}&issuer={urllib.parse.quote(issuer)}&digits=6&period=30"

def get_qr_svg(secret: str, username: str, issuer: str = "CricketDataLake") -> str:
    """Returns SVG representation of the TOTP QR Code."""
    uri = get_otp_uri(secret, username, issuer)
    return generate_qr_svg(uri, size=240)

def get_qr_data_uri(secret: str, username: str, issuer: str = "CricketDataLake") -> str:
    """Returns base64 data URI of the SVG QR Code for embedding in img tags."""
    svg = get_qr_svg(secret, username, issuer)
    b64 = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{b64}"
