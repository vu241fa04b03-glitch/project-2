from pymongo import MongoClient
client=MongoClient('mongodb+srv://vu241fa04b03_db_user:241fa04b03@cluster0.ri0axbf.mongodb.net/?appName=Cluster0')
db=client["E-Commerece"]
print("db connected")