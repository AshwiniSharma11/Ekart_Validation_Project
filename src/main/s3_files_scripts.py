import boto3
import configparser
from datetime import datetime
import os
from loguru import logger

config = configparser.ConfigParser()
config.read('config.ini')
access_key = config['aws']['access_key']
secret_key = config['aws']['secret_key']
bucket_name = config['aws']['bucket_name']

date = datetime.today().strftime("%Y%m%d")
current_date = datetime.today().strftime("%Y-%m-%d_%H:%M")

Temp_Folder = "files/s3_orderfiles"
os.makedirs(Temp_Folder, exist_ok=True)
Error_folder = "files/Error_Files"
os.makedirs(Error_folder, exist_ok=True)
error_file_path = os.path.join(Error_folder, "error_records.csv")

def s3_client(access_key, secret_key):
    try:
        s3 = boto3.client(
            "s3",
            aws_access_key_id = access_key,
            aws_secret_access_key = secret_key
        )
        logger.info(f's3 connection successful')
        return s3
    
    except Exception as e:
        logger.error(f'An Error "{e}" occured while connecting to s3', exc_info = True)
    
def s3_file_download(s3):

    try:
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
        # logger.info(local_files)
        # logger.info(s3_file_folder)
        logger.info(f"Incoming files have been Downloaded successfully.")
        
    except Exception as e:
        logger.error(f'An Error "{e}" occured while Downloading files from s3', exc_info = True)
    
    
def s3_file_upload(s3, rejected, file, file_path, error_file_path):
    
    try:
        if rejected:
            s3.upload_file(file_path, bucket_name, f"rejected_files/{date}/{file}")
            s3.upload_file(error_file_path, bucket_name, f"rejected_files/{date}/error_records_{file}")
            logger.info(f"Rejected and Error files have been sent successfully.")
        else:
            s3.upload_file(file_path, bucket_name, f"success_files/{date}/{file}")
            logger.info(f"Successful files have been sent successfully.")
        
    except Exception as e:
          logger.error(f'An Error "{e}" occured while Uploading files to s3', exc_info = True)
        
if __name__ == "___main__":
    s3 = s3_client()
    s3_file_download(s3)
    s3_file_upload(s3, True, "orders1.csv", "files\s3_orderfiles\orderfile_1.csv", "files\Error_Files\error_records.csv")