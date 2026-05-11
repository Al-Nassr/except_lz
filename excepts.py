#Вариант 4
import os.path
import pandas as pd


class ValidationError(Exception): 
    pass

class CheckingDataSet:                     
    def __init__(self, file_path):              
        self.file_path = file_path             
        self.structure = [
            "Участники гражданского оборота",
            "Тип операции", "Сумма операции",
            "Вид расчета", "Место оплаты",
            "Терминал оплаты",
            "Дата оплаты",
            "Время оплаты",
            "Результат операции",
            "Cash-back",
            "Сумма cash-back"
        ]
        self.data_types = ['object', 'object', 'float64', 'object', 'object', 'object', 'object', 'object', 'object', 'object', 'float64']
        self.errors_str = ""           


    def file_open_read(self):
        if os.path.isfile(self.file_path) == False:        
            raise FileNotFoundError(f"Возникла следующая ошибка: [Errno 2] No such file or directory: {self.file_path}")
        else:
            self.dataset = pd.read_csv(self.file_path)
            if len(self.dataset) == 0:
                raise ValidationError("Возникла следующая ошибка: Датафрейм пуст")
    

    def structure_check(self):             
        self.columns = self.dataset.columns.to_list()           
        if self.columns != self.structure:                      
            raise ValidationError("Структура датафрейма не соответствует ожидаемой:\n"     
            "- Названия столбцов не совпадают.\n"
            f"Ожидаемые: {self.structure}\n"
            f"Фактические: {self.columns}")
    
    def columns_type_check(self):              
        self.types = self.dataset.dtypes.astype(str).tolist()          
        for i in range(len(self.types)):                   
            if self.data_types[i] != self.types[i]:             
                self.errors_str += (f"В столбце {self.columns[i]} тип данных не соответствует ожидаемому\n"     
                f"Ожидается {self.data_types[i]}, Фактически {self.types[i]}\n")                                
        
        if len(self.errors_str) != 0:    
            raise ValidationError(self.errors_str)
