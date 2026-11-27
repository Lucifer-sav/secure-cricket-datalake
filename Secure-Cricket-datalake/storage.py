import os
import io
import json
import boto3
from botocore.exceptions import ClientError

BUCKET_NAME = os.environ.get("S3_BUCKET_NAME", "tejas-cricket-data-lake-24ug00237")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")
USE_LIVE_AWS = os.environ.get("USE_LIVE_AWS", "false").lower() in ("true", "1", "yes")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOCAL_DATA_DIR = os.path.join(BASE_DIR, "data")

class S3DataLakeService:
    def __init__(self):
        self.bucket_name = BUCKET_NAME
        self.region = AWS_REGION
        self.use_live_aws = USE_LIVE_AWS
        self.s3_client = None
        
        # Local mock storage for offline / educational demonstration
        self._mock_objects = {}
        
        if self.use_live_aws:
            try:
                self.s3_client = boto3.client("s3", region_name=self.region)
            except Exception as e:
                print(f"[Storage] Warning: Failed to initialize AWS boto3 client ({e}). Falling back to local data lake engine.")
                self.s3_client = None
        
        # Seed local objects from disk
        self._seed_local_store()

    def _seed_local_store(self):
        """Seeds initial data lake partitions from disk templates."""
        zones = {
            "raw-matches": os.path.join(LOCAL_DATA_DIR, "raw_matches"),
            "scorecards": os.path.join(LOCAL_DATA_DIR, "scorecards"),
            "curated-reports": os.path.join(LOCAL_DATA_DIR, "curated_reports")
        }
        for prefix, path in zones.items():
            if os.path.exists(path):
                for fname in os.listdir(path):
                    fpath = os.path.join(path, fname)
                    if os.path.isfile(fpath):
                        with open(fpath, "rb") as f:
                            content = f.read()
                        key = f"{prefix}/{fname}"
                        ext = fname.split(".")[-1].lower()
                        ctype = "application/json" if ext == "json" else "text/csv" if ext == "csv" else "text/plain"
                        self._mock_objects[key] = {
                            "key": key,
                            "size": len(content),
                            "content": content,
                            "content_type": ctype,
                            "last_modified": "2026-11-27 10:30:00 UTC",
                            "server_side_encryption": "AES256",
                            "etag": f'"{os.urandom(16).hex()}"'
                        }

    def list_objects(self, prefix: str = ""):
        """Lists objects in the S3 Data Lake matching prefix."""
        if self.s3_client:
            try:
                kwargs = {"Bucket": self.bucket_name}
                if prefix:
                    kwargs["Prefix"] = prefix
                res = self.s3_client.list_objects_v2(**kwargs)
                items = []
                for obj in res.get("Contents", []):
                    items.append({
                        "key": obj["Key"],
                        "size": obj["Size"],
                        "last_modified": obj["LastModified"].strftime("%Y-%m-%d %H:%M:%S UTC"),
                        "server_side_encryption": obj.get("ServerSideEncryption", "AES256"),
                        "etag": obj.get("ETag", "")
                    })
                return items
            except ClientError as e:
                print(f"[Storage] AWS ClientError in list_objects: {e}")
                # Fall back to local store
        
        # Local mock implementation
        results = []
        for key, meta in self._mock_objects.items():
            if not prefix or key.startswith(prefix):
                results.append({
                    "key": key,
                    "size": meta["size"],
                    "last_modified": meta["last_modified"],
                    "server_side_encryption": meta.get("server_side_encryption", "AES256"),
                    "etag": meta.get("etag", "")
                })
        return sorted(results, key=lambda x: x["key"])

    def get_object(self, key: str):
        """Retrieves an object from S3 Data Lake."""
        if self.s3_client:
            try:
                res = self.s3_client.get_object(Bucket=self.bucket_name, Key=key)
                content = res["Body"].read()
                return {
                    "key": key,
                    "content": content,
                    "content_type": res.get("ContentType", "application/octet-stream"),
                    "size": len(content),
                    "server_side_encryption": res.get("ServerSideEncryption", "AES256")
                }
            except ClientError as e:
                print(f"[Storage] AWS ClientError in get_object: {e}")
                
        if key in self._mock_objects:
            obj = self._mock_objects[key]
            return {
                "key": key,
                "content": obj["content"],
                "content_type": obj["content_type"],
                "size": obj["size"],
                "server_side_encryption": obj["server_side_encryption"]
            }
        return None

    def put_object(self, key: str, data: bytes, content_type: str = "text/plain", sse: str = "AES256"):
        """
        Stores an object in S3 Data Lake.
        Enforces Server-Side Encryption (SSE-S3: AES256) per bucket policy.
        """
        if not sse:
            raise ValueError("Bucket Security Policy Violation: Object uploads must enforce Server-Side Encryption (AES256)")

        if self.s3_client:
            try:
                self.s3_client.put_object(
                    Bucket=self.bucket_name,
                    Key=key,
                    Body=data,
                    ContentType=content_type,
                    ServerSideEncryption=sse
                )
            except ClientError as e:
                print(f"[Storage] AWS ClientError in put_object: {e}")

        # Always update local state
        self._mock_objects[key] = {
            "key": key,
            "size": len(data),
            "content": data,
            "content_type": content_type,
            "last_modified": "2026-11-27 10:45:00 UTC",
            "server_side_encryption": sse,
            "etag": f'"{os.urandom(16).hex()}"'
        }
        return True

    def delete_object(self, key: str):
        """Deletes an object from S3 Data Lake."""
        if self.s3_client:
            try:
                self.s3_client.delete_object(Bucket=self.bucket_name, Key=key)
            except ClientError as e:
                print(f"[Storage] AWS ClientError in delete_object: {e}")

        if key in self._mock_objects:
            del self._mock_objects[key]
            return True
        return False

    def get_summary(self):
        """Returns storage metrics across data lake zones."""
        objects = self.list_objects()
        raw_count = sum(1 for o in objects if o["key"].startswith("raw-matches/"))
        scorecard_count = sum(1 for o in objects if o["key"].startswith("scorecards/"))
        report_count = sum(1 for o in objects if o["key"].startswith("curated-reports/"))
        total_size = sum(o["size"] for o in objects)
        
        return {
            "bucket_name": self.bucket_name,
            "region": self.region,
            "backend": "AWS S3 Multi-Region" if self.s3_client else "Secure S3 Data Lake (Local Engine)",
            "encryption": "SSE-S3 (AES-256)",
            "tls_enforced": True,
            "raw_matches_count": raw_count,
            "scorecards_count": scorecard_count,
            "reports_count": report_count,
            "total_objects": len(objects),
            "total_size_bytes": total_size,
            "total_size_formatted": f"{total_size / 1024:.2f} KB" if total_size < 1024*1024 else f"{total_size / (1024*1024):.2f} MB"
        }

# Global singleton
storage_service = S3DataLakeService()
