import boto3
import configparser
from datetime import datetime
import os 
import pandas as pd
import csv

config = configparser.ConfigParser()
config.read('config.ini')
access_key = config['aws']['access_key']
secret_key = config['aws']['secret_key']
bucket_name = config['aws']['bucket_name']


s3 = boto3.client(
    "s3",
    aws_access_key_id = access_key,
    aws_secret_access_key = secret_key
)

# response = s3.list_buckets()
# for bucket in response['Buckets']:
#     print(bucket['Name'])

# bucket_name = "python-de-practice"


"""
getting all the files inside the 'incoming_files/{date} folder' 
Used - datetime lib, boto3
"""

date = datetime.today().strftime("%Y%m%d")
print(date)

files = []
objects = s3.list_objects_v2(Bucket = bucket_name, Prefix = f'incoming_files/{date}/')
# for obj in objects.get('Contents', []):
#     if not obj['Key'].endswith('/'):
#         print(obj['Key'])
        
"""
create a temp folder to store files of date folder
do validation process on the stored files
then delete temp folder
Used - os lib, boto3
"""


Temp_Folder = "s3_orderfiles"
os.makedirs(Temp_Folder, exist_ok=True)
Error_folder = "Error_Files"
os.makedirs(Error_folder, exist_ok=True)
error_file_path = os.path.join(Error_folder, "error_records.csv")

# local_files = []
# for obj in objects.get('Contents', []):
#     key = obj['Key']
#     if key.endswith('.csv'):
#         local_path = os.path.join(Temp_Folder, os.path.basename(key))
#         s3.download_file(bucket_name, key, local_path)
#         local_files.append(local_path)
# print(local_files)
        # print(obj['Key'])


with open("product_master.csv", "r", newline = "", encoding = "utf-8") as master_list:
    ml_reader = csv.reader(master_list)
    ml_header = next(ml_reader)
    ml_prod_list = []
    for ml_line in ml_reader:
        ml_temp_list = []
        prod_dict = {}
        for i in range(len(ml_line)):
            ml_temp_list.append((ml_header[i],ml_line[i]))
            prod_dict.update(ml_temp_list)
        ml_prod_list.append(prod_dict)
    # print(ml_prod_list)

    prod_id_list = []
    for products in ml_prod_list:
        prod_id_list.append(products.get('product_id'))
    # print(prod_id_list)

"""
on the downloaded files will do validation by loading in pandas
"""



for file in os.listdir(Temp_Folder):
    # print(file)
    file_path = os.path.join(Temp_Folder, file)
    
    
    
    with open(file_path, 'r', newline = "", encoding = "utf-8") as trans_file:
        # order_file = trans_file.read()
        # print(order_file)
        
        # for line in trans_file:
        #     order = line.strip()
        #     # print(order)
        #     header = order.split(",")
        #     # print(header)
        #     break
        
        # header = next(trans_file)
        
        # order_list = []
        
        # for line in trans_file:
        #     row = line.strip()
        #     order_row = row.split(',')
        #     temp_list = []
        #     order_dict = {}
        #     for i in range(len(order_row)):
        #         temp_list.append((header[i],order_row[i]))
        #     order_dict.update(temp_list)
        #     order_list.append(order_dict)
        # print(order_list)
         
        reader = csv.reader(trans_file)
        header = next(reader)
        # print('Header: ',header)
        
        order_list = []
        # for line in reader:
        #     # print((line))
        #     temp_list = []
        #     order_dict = {}
        #     for i in range(len(line)):
        #         temp_list.append((header[i],line[i]))
        #         order_dict.update(temp_list)
        #     order_list.append(order_dict)
        # # print(order_list)
        


            
    """
    Validation Rules:
    1. Date check - date<current date
    2. Product id in product id of master list
    3. Sales price = product quant x price [from the master's list]
    4. city in bangalore or mumbai
    
    ignoring - order of order id and null values
    
    Post validation file process:
    1. go through all the records
    2. success file - success file in s3
    3. error record - rejected file s3 > will append error flags with the distinct error after the loop runs completely will upload file
    4. And, append the errors with the record in a new column
    """
    
        with open(error_file_path, "w", newline = "", encoding = "utf-8") as error_file:
            writer = csv.writer(error_file)
            writer.writerow(['order_id', 'order_date', 'product_id', 'quantity', 'sales', 'city', 'Error'])
        
        
    # for record in order_list:
    #     # print(record)
    #     if not (record.get('city') == 'Bangalore' or record.get('city') == 'Mumbai'):
    #         print(f'City Mismatch Error record in file {file}')
    #         record.append('City Mismatch; ')
    #         writer.writerow(record)
    #     if not record.get('product_id') in prod_id_list:
    #         print(f'Product ID Mismatch Error record in file {file}')
    #         record.append('Product ID Mismatch; ')
    #         writer.writerow(record)

        order_id, order_date, product_id, quantity, sales, city = list[0], list[1], list[2], list[3], list[4], list[5]

            for line in reader:
                if not city == 'Bangalore' or city == 'Mumbai':
                    print(f'City Mismatch Error record in file {file}')
                    line.append('City Mismatch; ')
                    writer.writerow(line)
                if not product_id in prod_id_list:
                    print(f'Product ID Mismatch Error record in file {file}')
                    line.append('Product ID Mismatch; ')
                    writer.writerow(line)
                    
                    
# print(s3_file_folder[0])
# print(current_date)

# print(type(today_date))
# print(type(current_date))

# date1 = '8/22/2025'
# date2 = '8/25/2025'
# ndate1 = datetime.strptime(date1,"%m/%d/%Y").date()
# ndate2 = datetime.strptime(date2,"%m/%d/%Y").date()
# print(ndate1)
# print(ndate2)
# print(ndate2>ndate1)

# def correct_date(dt, od_dt):
#     dt = datetime.strptime(dt, "%Y%m%d").date()
#     print(dt)
#     od_dt = datetime.strptime(od_dt, "%m/%d/%Y").date()
#     print(od_dt)
#     if dt >= od_dt:
#         return True
#     else:
#         return False
# order_date = '8/23/2025'
# print(correct_date(date, order_date))