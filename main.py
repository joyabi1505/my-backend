from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId

app = FastAPI()

# Allow React frontend to talk to FastAPI backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
client = MongoClient("mongodb+srv://abi_15:joyabi_1505@blog.vnw1vfm.mongodb.net/?retryWrites=true&w=majority&appName=Blog")
db = client["test"]  # Replace with your DB name
collection = db["Blogs"]

# Convert ObjectId to string
def blog_serializer(blog):
    return {
        "_id": str(blog["_id"]),
        "title": blog.get("title", ""),
        "content": blog.get("content", "")
    }

# Pydantic model for input
class Blog(BaseModel):
    title: str
    content: str

# Root endpoint
@app.get("/")
def home():
    blogs = list(collection.find())
    return [blog_serializer(blog) for blog in blogs]


# ✅ Keep this
@app.post("/blogs")
def create_blog(blog: Blog):
    blog_dict = blog.dict()
    result = collection.insert_one(blog_dict)
    return {
        "message": "Blog published successfully",
        "inserted_id": str(result.inserted_id)
    }


# Fetch all blogs
@app.get("/blogs")
def get_blogs():
    blogs = list(collection.find())
    return [blog_serializer(blog) for blog in blogs]


