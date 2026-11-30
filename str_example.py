def main():
    client = Client('Volodya', 9999)
    print(client)

class Client:

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def __str__(self):
        status = 'бохатый'

        if self.balance < 100:
            status = 'не бохатый'

        return f'Клиент {status} [имя: {self.name}, баланс: {self.balance}]'

if __name__ == '__main__':
    main()