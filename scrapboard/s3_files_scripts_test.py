import boto3
import configparser
from datetime import datetime
import os

config = configparser.ConfigParser()
config.read('config.ini')
access_key = config['aws']['access_key']
secret_key = config['aws']['secret_key']
bucket_name = config['aws']['bucket_name']

date = datetime.today().strftime("%Y%m%d")
current_date = datetime.today().strftime("%Y-%m-%d_%H:%M")

Temp_Folder = "s3_orderfiles"
os.makedirs(Temp_Folder, exist_ok=True)
Error_folder = "Error_Files"
os.makedirs(Error_folder, exist_ok=True)
error_file_path = os.path.join(Error_folder, "error_records.csv")

def s3_client(access_key, secret_key):
    s3 = boto3.client(
        "s3",
        aws_access_key_id = access_key,
        aws_secret_access_key = secret_key
    )
    return s3
    
def s3_file_download(s3):

    objects = s3.list_objects_v2(Bucket = bucket_name, Prefix = f'incoming_files/{date}/')

    local_files = []
    s3_file_folder = []
    for obj in objects.get('Contents', []):
        key = obj['Key']
        if key.endswith('.csv'):
            local_path = os.path.join(Temp_Folder, os.path.basename(key))
            s3.download_file(bucket_name, key, local_path)
            local_files.append(local_path)
        if key.endswith('/'):
            s3_file_folder.append(key)
    print(local_files)
    print(s3_file_folder)
    print(f"Incoming files have been Downloaded successfully.")
    
    
def s3_file_upload(s3, rejected, file, file_path, error_file_path):
    if rejected:
        s3.upload_file(file_path, bucket_name, f"rejected_files/{date}/{file}")
        s3.upload_file(error_file_path, bucket_name, f"rejected_files/{date}/error_records_{file}")
        print(f"Rejected and Error files have been sent successfully.")
    else:
        s3.upload_file(file_path, bucket_name, f"success_files/{date}/{file}")
        print(f"Successful files have been sent successfully.")
        
        
if __name__ == "___main__":
    s3 = s3_client()
    s3_file_download(s3)
    s3_file_upload(s3, True, "orders1.csv", "s3_orderfiles\orderfile_1.csv", "Error_Files\error_records.csv")