from random import randint
from datetime import datetime, timedelta
import requests


class Pokemon:
    pokemons = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer   
        self.last_feed_time = datetime.now()
        self.pokemon_number = randint(1,1000)
        self.hp = randint(1, 100)
        self.power = randint(10, 30)
        self.img = self.get_img()
        self.name = self.get_name()
        self.height = self.get_height()
        self.moves = self.get_moves()

        Pokemon.pokemons[pokemon_trainer] = self

    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['sprites']["other"]['official-artwork']["front_default"])
        else:
            return "no img"


    # Метод для получения имени покемона через API
    def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return (data['forms'][0]['name'])
        else:
            return "pikachu"


    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покеомона: {self.name}\nЗдоровье: {self.hp}\nСила: {self.power}"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    # Метод для получение высоты покемона 
    def get_height(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return f"Его высота: {(data['height'])}"
        else:
            return "no height"

    def get_moves(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return f"Его способность: {(data['moves'][0]['move']['name'])}"
        else:
            return "no moves"

    def show_height(self):
        return self.height
    
    def show_moves(self):
        return self.moves

    def attack(self, enemy):
        if isinstance(enemy, Wizard): # Проверка на то, что enemy является типом данных Wizard (является экземпляром класса Волшебник)
            chance = randint(1,3)
            if chance == 1:
                return "Покемон-волшебник применил щит в сражении"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}! "
        
    def feed(self, feed_interval = 20, hp_increase = 10 ):
        current_time = datetime.now()  
        delta_time = timedelta(hours=feed_interval)  
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {self.last_feed_time+delta_time}"

class Wizard(Pokemon):
    def attack(self, enemy):
        return super().attack(enemy)
    
    def feed(self):
        return super().feed(hp_increase=20)
    
    def info(self):
        return "У тебя покемон волшебник!" + super().info()

class Fighter(Pokemon):
    def attack(self, enemy):
        super_power = randint(5,15)
        self.power += super_power
        result = super().attack(enemy)
        self.power -= super_power
        return result + f"\nБоец применил супер-атаку силой:{super_power}"
    
    def feed(self):
        return super().feed(feed_interval=10)
        
    def info(self):
        return "У тебя покемон боец!" + super().info()
    
wizard = Wizard('username1')
fighter = Fighter('username2')

print(wizard.info())
print("#######")
print(fighter.info())
print("_____")
print(wizard.attack(fighter))
print(fighter.attack(wizard))
print(wizard.feed())
