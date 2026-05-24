import os
from dotenv import load_dotenv

load_dotenv()

def load_docs_from_folder(folder="data/"):
    all_text = []
    
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        
        if filename.endswith(".pdf"):
            try:
                from pypdf import PdfReader
                reader = PdfReader(filepath)
                text = " ".join(
                    page.extract_text() for page in reader.pages
                    if page.extract_text()
                )
                all_text.append({"filename": filename, "text": text})
                print(f"✅ Loaded {filename}")
            except Exception as e:
                print(f"❌ Error reading {filename}: {e}")
                
        elif filename.endswith(".txt"):
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    all_text.append({"filename": filename, "text": f.read()})
                    print(f"✅ Loaded {filename}")
            except Exception as e:
                print(f"❌ Error reading {filename}: {e}")
    
    if not all_text:
        print("⚠️ No documents found in data/ folder")
    
    return all_text

def download_from_s3():
    import boto3
    print("📥 Connecting to S3...")
    s3 = boto3.client(
        "s3",
        aws_access_key_id     = os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key = os.getenv("AWS_SECRET_ACCESS_KEY"),
        region_name           = os.getenv("AWS_REGION")
    )
    bucket = os.getenv("AWS_BUCKET_NAME")
    os.makedirs("data", exist_ok=True)
    response = s3.list_objects_v2(Bucket=bucket)
    if "Contents" not in response:
        print("⚠️ No files found in S3 bucket")
        return []
    downloaded = []
    for obj in response["Contents"]:
        filename = obj["Key"]
        local_path = os.path.join("data", filename)
        print(f"⬇️ Downloading {filename}...")
        s3.download_file(bucket, filename, local_path)
        downloaded.append(local_path)
    print(f"✅ Downloaded {len(downloaded)} files from S3")
    return downloaded

def load_docs_from_s3():
    download_from_s3()
    return load_docs_from_folder("data/")