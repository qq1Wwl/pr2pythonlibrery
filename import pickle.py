import pickle
import os

class Book:
    def __init__(self, name, after):
        self._name = name
        self._after = after
        self._dostyp = True
        self._client = None
    
    def vidacha(self, clientname=None):
        if self._dostyp == True:
            self._dostyp = False
            self._client = clientname
            return True
        else:
            return False
    
    def zdacha(self):
        if self._dostyp == False:
            self._dostyp = True
            self._client = None
            return True
        else:
            return False
    
    def prosmotr(self):
        status = "доступна" if self._dostyp else f"выдана ({self._client})"
        print(f"{self._name}, {self._after}, {status}")
    
    def delete(self, books):
        for i, book in enumerate(books):
            if book._name == self._name and book._after == self._after:
                books.pop(i)
                return True

class User:
    def __init__(self, name):
        self._name = name
    
    def info(self):
        return self._name

class Client(User):
    def __init__(self, name):
        super().__init__(name)
        self._listbook = []
    
    def takebook(self, book):
        self._listbook.append(book._name)
    
    def slivbook(self, book_name):
        if book_name in self._listbook:
            self._listbook.remove(book_name)
            return True
        else:
            print("Ошибка: у вас нет такой книги")
            return False
    
    def prosmotr(self):
        if not self._listbook:
            print("У вас нет книг")
        else:
            for i, book in enumerate(self._listbook, 1):
                print(f"{i}. {book}")

class Bibler(User):
    pass

def save_data(books, users, filename="library_data.pkl"):
    try:
        data = {
            'books': books,
            'users': users
        }
        with open(filename, 'wb') as file:
            pickle.dump(data, file)
        print("Данные сохранены")
        return True
    except Exception as e:
        print(f"Ошибка сохранения: {e}")
        return False

def load_data(filename="library_data.pkl"):
    try:
        if os.path.exists(filename):
            with open(filename, 'rb') as file:
                data = pickle.load(file)
            print(f"Загружено {len(data.get('books', []))} книг и {len(data.get('users', []))} пользователей")
            return data.get('books', []), data.get('users', [])
        else:
            print("Файл с данными не найден. Создана новая база данных.")
            return [], []
    except Exception as e:
        print(f"Ошибка загрузки: {e}")
        return [], []

def biblermenu(books, users):
    while True:
        print("\nМеню библиотекаря:")
        print("1. Добавить книгу")
        print("2. Удалить книгу")
        print("3. Зарегистрировать пользователя")
        print("4. Показать всех пользователей")
        print("5. Показать все книги")
        print("6. Назад")
        
        choice = input("Выберите: ")
        
        if choice == "1":
            name = input("Название книги: ").strip()
            after = input("Автор книги: ").strip()
            if name and after:
                newbook = Book(name, after)
                books.append(newbook)
                save_data(books, users)
                print(f"Книга '{name}' добавлена")
            else:
                print("Название и автор не могут быть пустыми")
                
        elif choice == "2":
            if not books:
                print("Нет книг для удаления")
                continue
                
            print("Список книг:")
            for i, book in enumerate(books, 1):
                print(f"{i}. ", end="")
                book.prosmotr()
            
            try:
                num = int(input("Номер книги для удаления: "))
                if 1 <= num <= len(books):
                    book = books[num-1]
                    book.delete(books)
                    save_data(books, users)
                    print("Книга удалена")
                else:
                    print("Неверный номер")
            except:
                print("Ошибка ввода")
                
        elif choice == "3":
            name = input("Имя нового пользователя: ").strip()
            if name:
                for user in users:
                    if user._name == name:
                        print("Пользователь с таким именем уже существует")
                        break
                else:
                    newuser = Client(name)
                    users.append(newuser)
                    save_data(books, users)
                    print(f"Пользователь {name} зарегистрирован")
            else:
                print("Имя не может быть пустым")
                
        elif choice == "4":
            print("Список пользователей:")
            if not users:
                print("Нет пользователей")
            else:
                for i, user in enumerate(users, 1):
                    if isinstance(user, Client):
                        print(f"{i}. Клиент: {user.info()} (книг: {len(user._listbook)})")
                    else:
                        print(f"{i}. Библиотекарь: {user.info()}")
                        
        elif choice == "5":
            print("Список книг:")
            if not books:
                print("Нет книг")
            else:
                for i, book in enumerate(books, 1):
                    print(f"{i}. ", end="")
                    book.prosmotr()
                    
        elif choice == "6":
            break
            
        else:
            print("Неверный выбор")

def clientmenu(books, users):
    print("Выберите пользователя:")
    
    clientlist = []
    for user in users:
        if isinstance(user, Client):
            clientlist.append(user)
    
    for i, client in enumerate(clientlist, 1):
        print(f"{i}. {client.info()} (книг: {len(client._listbook)})")
    print(f"{len(clientlist)+1}. Новый пользователь")
    
    try:
        choice = int(input("Ваш выбор: "))
        
        if choice == len(clientlist)+1:
            name = input("Введите ваше имя: ").strip()
            if name:
                for user in users:
                    if user._name == name:
                        print("Пользователь с таким именем уже существует")
                        return
                newclient = Client(name)
                users.append(newclient)
                save_data(books, users)
                currentclient = newclient
                print(f"Добро пожаловать, {name}!")
            else:
                print("Имя не может быть пустым")
                return
        elif 1 <= choice <= len(clientlist):
            currentclient = clientlist[choice-1]
            print(f"Здравствуйте, {currentclient.info()}!")
        else:
            print("Неверный выбор")
            return
    except:
        print("Ошибка ввода")
        return
    
    while True:
        print("\nМеню клиента:")
        print("1. Показать доступные книги")
        print("2. Взять книгу")
        print("3. Вернуть книгу")
        print("4. Мои книги")
        print("5. Назад")
        
        choice = input("Выберите: ")
        
        if choice == "1":
            print("Доступные книги:")
            found = False
            for i, book in enumerate(books, 1):
                if book._dostyp:
                    print(f"{i}. ", end="")
                    book.prosmotr()
                    found = True
            
            if not found:
                print("Нет доступных книг")
                
        elif choice == "2":
            availablebooks = []
            print("Доступные книги:")
            for i, book in enumerate(books):
                if book._dostyp:
                    availablebooks.append(book)
                    print(f"{len(availablebooks)}. ", end="")
                    book.prosmotr()
            
            if not availablebooks:
                print("Нет доступных книг")
                continue
                
            try:
                num = int(input("Номер книги: "))
                if 1 <= num <= len(availablebooks):
                    book = availablebooks[num-1]
                    if book.vidacha(currentclient._name):
                        currentclient.takebook(book)
                        save_data(books, users)
                        print(f"Книга '{book._name}' выдана")
                    else:
                        print("Книга не может быть выдана")
                else:
                    print("Неверный номер")
            except:
                print("Ошибка ввода")
                
        elif choice == "3":
            if not currentclient._listbook:
                print("У вас нет книг")
                continue
                
            print("Ваши книги:")
            currentclient.prosmotr()
            
            try:
                num = int(input("Номер книги для возврата: "))
                if 1 <= num <= len(currentclient._listbook):
                    bookname = currentclient._listbook[num-1]
                    
                    for book in books:
                        if book._name == bookname and book._client == currentclient._name:
                            if book.zdacha():
                                currentclient.slivbook(bookname)
                                save_data(books, users)
                                print(f"Книга '{bookname}' возвращена")
                            break
                    else:
                        print("Книга не найдена или вы не ее брали")
                else:
                    print("Неверный номер")
            except:
                print("Ошибка ввода")
                
        elif choice == "4":
            currentclient.prosmotr()
            
        elif choice == "5":
            break
            
        else:
            print("Неверный выбор")

def main():
    books, users = load_data()
    
    if not users:
        default_bibler = Bibler("Библиотекарь")
        users.append(default_bibler)
        save_data(books, users)
        print("Создан библиотекарь по умолчанию")
    
    while True:
        print("\nВыберите вариант входа:")
        print("1. Войти как библиотекарь")
        print("2. Войти как клиент")
        print("3. Выйти")
        
        vvod = input("Ваш выбор: ").strip()
        
        if vvod == "1":
            print("Вы вошли как библиотекарь")
            biblermenu(books, users)
        elif vvod == "2":
            print("Вы вошли как пользователь")
            clientmenu(books, users)
        elif vvod == "3":
            save_data(books, users)
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()