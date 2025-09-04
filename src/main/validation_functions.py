from datetime import datetime
import csv
from loguru import logger


def master_list():
    try: 
        with open("files\product_master.csv", "r", newline = "", encoding = "utf-8") as master_list:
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
            logger.info(f'Master\'s Prod list is generated')

            prod_id_list = []
            for products in ml_prod_list:
                prod_id_list.append(products.get('product_id'))
            logger.info(f'Master\'s Prod ID list is generated')
            
            return ml_prod_list, prod_id_list
    
    except Exception as e:
        logger.error(f'An Error "{e}" occured while getting Master Product file data', exc_info = True)
        

def correct_price(pd_id, qty, sales, ml_prod_list):
    try:
        prod_price = ''
        for k in ml_prod_list:
            if k.get('product_id') == pd_id:
                prod_price = int(k.get('price'))
                # print(type(prod_price))
                # print(type(qty))
                qty = int(qty)
                if qty*prod_price == int(sales):
                    # logger.info(f"correct_price() ran successfully") 
                    return True
                else:
                    # logger.info(f"correct_price() ran successfully ") 
                    return False
                   
    except Exception as e:
        logger.error(f'An Error "{e}" occured while running correct_price()', exc_info = True)
            

def correct_date(dt, od_dt):
    try:
        dt = datetime.strptime(dt, "%Y%m%d").date()
        if od_dt.strip():
            od_dt = datetime.strptime(od_dt, "%m/%d/%Y").date()
            if dt >= od_dt:
                # logger.info(f"correct_date() ran successfully")
                return True
            else:
                # logger.info(f"correct_date() ran successfully")
                return False
        else:
            # logger.info(f"correct_date() ran successfully")
            return False
        
    except Exception as e:
        logger.error(f'An Error "{e}" occured while running correct_date()', exc_info = True)
    

if __name__ == "__main__":
    ml_prod_list, prod_id_list = master_list()
    print('prod list, ',ml_prod_list)
    print('prod id, ',prod_id_list)
    cor_price = correct_price("100","4", "150000", ml_prod_list)
    print(cor_price)
    cor_date = correct_date('20250823','08/2025')
    print(cor_date)