#Вариант 4
import os.path
import pandas as pd


class ValidationError(Exception): #Пользовательское исключение, из лекции
    pass

class CheckingDataSet:                      #Класс проверки датасета
    def __init__(self, file_path):              
        self.file_path = file_path              #ипользовал типы данных pandas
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
        self.errors_str = ""            #пустая строка для записи в нее ошибок в типах данных столбцов


    def file_open_read(self):
        if os.path.isfile(self.file_path) == False:         #проверка на существование файла в указанной директории, если файла в директории нет, то ошибка
            raise FileNotFoundError(f"Возникла следующая ошибка: [Errno 2] No such file or directory: {self.file_path}")
        else:
            self.dataset = pd.read_csv(self.file_path) #если файл есть, то открываем его и проверяем на пустоту, где len кол-во строк датафрейма, если 0, то ошибка пустого датафрейма
            if len(self.dataset) == 0:
                raise ValidationError("Возникла следующая ошибка: Датафрейм пуст")
    

    def structure_check(self):              #проверяем структуру датасета
        self.columns = self.dataset.columns.to_list()           #получаю в виде списка все названия колонн датасета 
        if self.columns != self.structure:                      #и сравниваю с ожидаемыми названиями
            raise ValidationError("Структура датафрейма не соответствует ожидаемой:\n"      #если названия не совпали - ошибка
            "- Названия столбцов не совпадают.\n"
            f"Ожидаемые: {self.structure}\n"
            f"Фактические: {self.columns}")
    
    def columns_type_check(self):               #проверка на типы данных в колоннах
        self.types = self.dataset.dtypes.astype(str).tolist()           #получил типы данных колонн в список 
        for i in range(len(self.types)):                   #проревка ожидаемого типа данных с реальным для каждой колонки
            if self.data_types[i] != self.types[i]:             #если типы не совпали, то добавляем об этом запись в строку с ошибками
                self.errors_str += (f"В столбце {self.columns[i]} тип данных не соответствует ожидаемому\n"     
                f"Ожидается {self.data_types[i]}, Фактически {self.types[i]}\n")                                
        
        if len(self.errors_str) != 0:    
            raise ValidationError(self.errors_str)