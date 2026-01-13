import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        if 40 < len(name) or len(name) == 0:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
             self.__name_items.remove(name)
             self.__number_items -= 1
    
    def check_amount(self):
        total = []
        for i in self.__name_items:
            total.append(self.__item_price[i])
        if self.__number_items > 10:
            return sum(total) * 0.9
        else:
            return sum(total)
        
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for i in self.__name_items:
            if self.__tax_rate[i] == 20:
                twenty_percent_tax.append(i)
                total.append(self.__item_price[i])
            else:
                continue
        if self.__number_items > 10:
            return sum(total) * 0.9 * 0.2
        else:
            return sum(total) * 0.2
            
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []

        for i in self.__name_items:
            if self.__tax_rate[i] == 10:
                ten_percent_tax.append(i)
                total.append(self.__item_price[i])
        if self.__number_items > 10:
            return sum(total) * 0.9 * 0.1
        else:
            return sum(total) * 0.1

    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()


    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, int):  
            raise ValueError('Необходимо ввести цифры')
        if len(str(telephone_number)) > 10:
            raise  ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return "+7" + str(telephone_number) 
    
    @staticmethod
    def get_date_and_time():
        date_and_time = []

        now = datetime.datetime.now()

        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]
        ]

        for item in date:
            date_and_time.append(f'{item[0]}: {item[1](now)}')

        return date_and_time


"""
Для самопроверки

## 1 and 2
x = OnlineSalesRegisterCollector()
print(x.add_item_to_cheque('кола'))
print(x.number_items)
print(x.name_items)

## 3
x = OnlineSalesRegisterCollector()
x.add_item_to_cheque('кола')
print(x.add_item_to_cheque('печенье'))
x.delete_item_from_check('кола')
print(x.number_items)
print(x.name_items)

## 4
x = OnlineSalesRegisterCollector()
x.add_item_to_cheque('кола')
x.add_item_to_cheque('печенье')
print(x.check_amount())

## 5
x = OnlineSalesRegisterCollector()
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
x.add_item_to_cheque('кола')
print(x.twenty_percent_tax_calculation())

## 6
x = OnlineSalesRegisterCollector()
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кефир')
print(x.ten_percent_tax_calculation())

## 7
x = OnlineSalesRegisterCollector()
x.add_item_to_cheque('кефир')
x.add_item_to_cheque('кола')
print(x.total_tax())

## 8
print(OnlineSalesRegisterCollector.get_telephone_number('11111'))

## 9
print(OnlineSalesRegisterCollector.get_date_and_time())
"""