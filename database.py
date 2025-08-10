from pymongo import MongoClient
import certifi

MONGO_URI = "mongodb+srv://abi_15:joyabi_1505@blog.vnw1vfm.mongodb.net/?retryWrites=true&w=majority&appName=Blog"

# Use certifi to avoid SSL certificate issues
client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())

db = client["Blog"]#atabase name
collection = db["Blogs"]  # collection name