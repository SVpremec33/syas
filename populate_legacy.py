from pymongo import MongoClient
import random

client = MongoClient("mongodb://localhost:27017")
legacy_db = client["legacy_db"]

# ------------------- users -------------------
users = legacy_db["users"]
users.drop()  # очистим на всякий случай

names = ["Анна", "Иван", "Ольга", "Дмитрий", "Сергей", "Екатерина", "Мария", "Алексей", "Наталья", "Павел",
         "Татьяна", "Юлия", "Владимир", "Алина", "Кирилл", "Олег", "Светлана", "Михаил", "Александра", "Игорь",
         "Елена", "Роман", "Ирина", "Никита", "Анастасия", "Виктор", "Людмила", "Григорий", "Оксана", "Константин",
         "Виктория", "Денис", "Валентина", "Станислав", "Вероника", "Фёдор", "Евгения", "Анатолий", "Лариса",
         "Валерий", "Марина", "Артур", "Кристина", "Пётр", "Валентина", "Борис", "Юлия", "Надежда", "Максим"]

user_docs = []
for i in range(1, 51):
    user_docs.append({
        "_id": i,
        "name": random.choice(names),
        "email": f"user{i}@example.com",
        "age": random.randint(20, 60)
    })

users.insert_many(user_docs)

# ------------------- orders -------------------
orders = legacy_db["orders"]
orders.drop()

products = ["Книга", "Телефон", "Чайник", "Ноутбук", "Кофемашина", "Планшет", "Смарт-часы", "Наушники"]

order_docs = []
order_id = 101
for i in range(50):  # создаём 50 заказов
    order_docs.append({
        "_id": order_id,
        "user_id": random.randint(1, 50),
        "product": random.choice(products),
        "quantity": random.randint(1, 5),
        "price": random.randint(500, 20000)
    })
    order_id += 1

orders.insert_many(order_docs)

print("✅ 50 тестовых пользователей и 50 заказов созданы в legacy_db")
