from collections import UserDict
from typing import List

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    def __init__(self, value):
        if len(value) > 3:
            super().__init__(value)
        else:
            raise NameTooShortError("⚠️ No name or name is too short, need more than 2 symbols")
            


class Phone(Field):
    def __init__(self, value):
        if self.isValid(value):
           super().__init__(value)
        else:
            raise PhoneNotValidFormatError("⚠️ Phone has to be in 10-digit format")
    
    def edit(self, value):
        if self.isValid(value):
            self.value = value
        else:
            raise PhoneNotValidFormatError("⚠️ Phone has to be in 10-digit format")
        
    def isValid(self, value):
        return len(value) == 10 and value.isdigit()


class Record:
    name: Name
    phones: List[Phone]
    
    def __init__(self, name):
        try:
            self.name = Name(name)
            self.phones = []
        except NameTooShortError as e:
            print (e)

    def add_phone(self, value: str):
        try:
            phone = Phone(value)
            self.phones.append(phone)
        except PhoneNotValidFormatError as e:
            print (e)
            
    def remove_phone(self, value: str):
        phone = self.find_phone(value)
        if phone:
            self.phones.remove(phone)
        else:
            print("There is no such phone")
         
    def edit_phone(self, value: str, newValue: str):
        phone = self.find_phone(value)
        if phone:
            try:
                phone.edit(newValue)
            except PhoneNotValidFormatError as e:
                print (e)
        else:
            print("There is no such phone")

    def find_phone(self, value: str) -> Phone:
        phone = next((p for p in self.phones if p.value == value), None)
        return phone
        
    def __str__(self):
        if not getattr(self, "name", None): return "No record was created"
        else: return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict[str, Record]):
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    def find(self, name: str) -> Record:
        return self.data.get(name)
    
    def delete(self, name: str):
        self.data.pop(name, None)
        


class NameTooShortError(Exception):
    pass


class PhoneNotValidFormatError(Exception):
    pass


book = AddressBook()

john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")
book.add_record(john_record)


jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)
for name, record in book.data.items():
    print(record)
print("*" * 10)

john = book.find("John")
john.edit_phone("1234567890", "1112223333")
print(john)
print("*" * 10)

found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")
print("*" * 10)

book.delete("Jane")
for name, record in book.data.items():
    print(record)


