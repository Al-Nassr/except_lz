from excepts import ValidationError
from excepts import CheckingDataSet


def main():
    file = CheckingDataSet('D:\прога\\var4.csv')        
    try:                        
        file.file_open_read()   
        file.structure_check()  

    except FileNotFoundError as e:
        print(e)

    except ValidationError as e:
        print(e)
    
    try:                            
        file.columns_type_check()

    except ValidationError as e:
        print(e)

    else:                           
        print('Чтение датафрейма завершено успешно.')


if __name__ == '__main__':
    main()
