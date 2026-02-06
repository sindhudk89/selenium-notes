from openpyxl import Workbook
workbook = Workbook()

worksheet = workbook.active
worksheet.title = 'test'

worksheet['A1']= 'name'
worksheet['B1']= 'place'
worksheet['C1']= 'email id '
worksheet['D1']= 'phone'

data_list = [
    ['sindhu','Bangalore', 'sindhu@gmail.com', '8197799176'],
    ['bindu', 'Mysore', 'bindu@gmail.com', '8767183452']
]
for data in data_list:
    worksheet.append(data)

workbook.save("test.xlsx")