from pymongo import MongoClient
import certifi
import ssl

try:
    ssl_context = ssl.create_default_context()
    ssl_context.minimum_version = ssl.TLSVersion.TLSv1_2
    ssl_context.load_verify_locations(certifi.where())

    client = MongoClient(
        "mongodb+srv://abi_15:joyabi_1505@blog.vnw1vfm.mongodb.net/Blog?retryWrites=true&w=majority&appName=Blog",
        tls=True,
        tlsCAFile=certifi.where(),
        ssl_context=ssl_context
    )

    print("✅ Connected to MongoDB Atlas:", client.server_info())

except Exception as e:
    print("❌ Connection failed:", e)
