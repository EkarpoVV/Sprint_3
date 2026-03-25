import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    ...# допиши код здесь 
    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        elif name not in self.__item_price:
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
        total =  []
        x = 0
        for i in self.__name_items:            
            x += self.__item_price.get(i)
        if self.__number_items > 10:
            x = x * 0.9
            return x
        else: 
            return x        
    
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for i in self.__name_items:
            rate = self.__tax_rate.get(i)
            if rate == 20:          
                twenty_percent_tax.append(i)
                price = self.__item_price.get(i)
                total.append(price)
        
        amount = sum(total)
        if self.__number_items > 10:
            amount = (amount * 0.9) * 0.2
            return amount
        else: 
            amount = amount * 0.2
            return amount  

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for i in self.__name_items:
            rate = self.__tax_rate.get(i)
            if rate == 10:          
                ten_percent_tax.append(i)
                price = self.__item_price.get(i)
                total.append(price)
        

        amount = sum(total)
        if self.__number_items > 10:
            amount = (amount * 0.9) * 0.1
            return amount
        else: 
            amount = amount * 0.1
            return amount 
    
    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
    @staticmethod
    def get_telephone_number(telephone_number):
        if  isinstance(telephone_number, float):
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return '+7' + str(telephone_number)


#print(OnlineSalesRegisterCollector.get_telephone_number(91621242354356346436))

a = OnlineSalesRegisterCollector()
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('кола')
print(a.name_items)
print(a.check_amount())
print(a.number_items)
print(a.twenty_percent_tax_calculation())
print(a.total_tax())
print(a.ten_percent_tax_calculation())
