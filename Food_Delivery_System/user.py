from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, user_id, name, phone, email, password):
        self.__user_id = user_id
        self.__name = name
        self.__phone = phone
        self.__email = email
        self.__password = password

    # Getters
    def get_user_id(self):
        return self.__user_id

    def get_name(self):
        return self.__name

    def get_phone(self):
        return self.__phone

    def get_email(self):
        return self.__email

    def get_password(self):
        return self.__password

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_phone(self, phone):
        self.__phone = phone

    def set_email(self, email):
        self.__email = email

    def set_password(self, password):
        self.__password = password

    # Login
    def login(self, email, password):
        if self.__email == email and self.__password == password:
            print(f"Welcome {self.__name}")
            return True
        print("Invalid Email or Password")
        return False

    def logout(self):
        print(f"Thank You {self.__name}")

    @abstractmethod
    def display_profile(self):
        pass


class Customer(User):
    def __init__(self, user_id, name, phone, email, password, address):
        super().__init__(user_id, name, phone, email, password)
        self.__address = address
        self.__orders = []

    def get_address(self):
        return self.__address

    def add_order(self, order):
        self.__orders.append(order)

    def display_orders(self):
        if not self.__orders:
            print("No Orders Yet.")
            return

        for order in self.__orders:
            order.display_order()

    def display_profile(self):
        print("\n===== CUSTOMER =====")
        print("ID      :", self.get_user_id())
        print("Name    :", self.get_name())
        print("Phone   :", self.get_phone())
        print("Email   :", self.get_email())
        print("Address :", self.__address)


class RestaurantOwner(User):
    def __init__(self, user_id, name, phone, email, password, restaurant_name):
        super().__init__(user_id, name, phone, email, password)
        self.__restaurant_name = restaurant_name

    def get_restaurant_name(self):
        return self.__restaurant_name

    def display_profile(self):
        print("\n===== RESTAURANT OWNER =====")
        print("ID         :", self.get_user_id())
        print("Name       :", self.get_name())
        print("Phone      :", self.get_phone())
        print("Email      :", self.get_email())
        print("Restaurant :", self.__restaurant_name)