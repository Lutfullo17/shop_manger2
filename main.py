# title
# price
# year
from itertools import product


# 5 ta clacc


class Product:
    def __init__(self,title, price, year):
        self.title = title
        self.price = price
        self.year = year

    def info(self):
        print(f"Title: {self.title}, price: {self.price}, year:  {self.year}")


all_baza = []


class Mashina(Product):
    def __init__(self,title, price,year,dvigatel, balon):
        super().__init__(title,price,year)
        self.dvigatel = dvigatel
        self.balon = balon


    def add_car(self):
        title = input("Title kiriting: ")
        price = int(input("Price kiriting: "))
        year = int(input("Year kiriting: "))
        dvigatel = input("Dvigatel qaysi: ")
        balon = int(input("Balon Razmerini Kiriting: "))

        a = Mashina(title,price,year,dvigatel,balon)
        car_baza.append(a)
        all_baza.append(a)

        print("Mashina Mufaqiyatli Qo'shildi ")


    def delete_car(self):
        title = input("Title Kirirting: ")
        for item in car_baza:
            if item.title == title:
                self.car_view()
                car_baza.remove(item)
                all_baza.remove(item)
                print("Mashina Mufaqiyatli O'chirildi ")
                break
        else:
            print("Mashina bazasidan malumot topilmadi")





    def car_view(self):
        print(f"Title: {self.title}, price: {self.price}, year:  {self.year}, Dvigatel: {self.dvigatel}, Balon: {self.balon} ")


car_baza = []



class Telefon(Product):
    def __init__(self, title, price, year, camera, sim_karta):
        super().__init__(title, price, year)
        self.camera = camera
        self.sim_karta = sim_karta

    def add_phone(self):
        title = input("Title kiriting: ")
        price = int(input("Price kiriting: "))
        year = int(input("Year kiriting: "))
        camera = input("Camera px: ")
        sim_karta = int(input("Simkarta Kiriting: "))

        a = Telefon(title,price,year,camera,sim_karta)
        phone_baza.append(a)
        all_baza.append(a)

        print("Mashina Mufaqiyatli Qo'shildi ")


    def delete_phone(self):
        title = input("Title Kirirting: ")
        for item in car_baza:
            if item.title == title:
                self.phone_view()
                phone_baza.remove(item)
                all_baza.remove(item)
                print("Telefon Mufaqiyatli O'chirildi ")
                break
        else:
            print("Telefon bazasidan malumot topilmadi")





    def phone_view(self):
        print(f"Title: {self.title}, price: {self.price}, year:  {self.year}, Camera: {self.camera}, Sim Karta: {self.sim_karta} ")


phone_baza = []



class Noutbook(Product):

    def __init__(self, title, price, year, operatsion_tizim, ram):
        super().__init__(title, price, year)
        self.operatsion_tizim = operatsion_tizim
        self.ram = ram

    def add_phone(self):
        title = input("Title kiriting: ")
        price = int(input("Price kiriting: "))
        year = int(input("Year kiriting: "))
        operatsion = input("Camera px: ")
        ram = int(input("Simkarta Kiriting: "))

        a = Telefon(title,price,year,operatsion,ram)
        noutbook_baza.append(a)
        all_baza.append(a)

        print("Mashina Mufaqiyatli Qo'shildi ")


    def delete_phone(self):
        title = input("Title Kirirting: ")
        for item in car_baza:
            if item.title == title:
                self.noutbook_view()
                noutbook_baza.remove(item)
                all_baza.remove(item)
                print("Noutbook Mufaqiyatli O'chirildi ")
                break
        else:
            print("Noutbook bazasidan malumot topilmadi")





    def noutbook_view(self):
        print(f"Title: {self.title}, price: {self.price}, year:  {self.year}, Camera: {self.operatsion_tizim}, Sim Karta: {self.ram} ")


noutbook_baza = []


