from loguru import logger

header = ['id','product','price'] 
# line = ['1','apple','50000']
# # header[0] = line[0]
# # header[1] = line[1]
# # header[2] = line[2]

new_list = []
# dict = {}
# for key in header:
#     for value in line:
#         list.append((key,value))
#         break
# for key,value in list:
#     dict[key] = value
# print(list)
# print(dict)

# with open("s3_orderfiles\orderfile_1.csv", "r") as file:
#     for line in file:
#         order = line.strip()
#         print(order)
#         order_list = order.split(',')
#         print(order_list)

# list.append({'id':'1','prod':'Apple','price':'100'})
# print(list)

nest_list = [
    ['1','apple','100'],
    ['2','sony','50'],
    ['3','google','70']
]

# for list in nest_list:
#     temp_list = []
#     dict = {}
#     for i in range(len(list)):
#         temp_list.append((header[i],list[i]))
#     dict.update(temp_list)
#     # print(dict)
#     new_list.append(dict)
# print(new_list)

logger.info(f"First list in nest_list is {nest_list[0]}")