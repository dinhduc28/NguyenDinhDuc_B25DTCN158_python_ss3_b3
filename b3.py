for people_number in range(1, 4):

    id_people = input('nhập id: ').strip()
    name_people = input('nhập tên: ').strip()
    working_department = input('vị trí: ').strip() # .strip() bỏ khoảng trắng đầu cuối của chuỗi

    

    if id_people == '' or name_people == '':
        print('lỗi')

    else:
        print('id:', id_people)
        print('tên:', name_people)
        print('vị trí:', working_department)