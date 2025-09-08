from pymongo import MongoClient
import certifi
from .embedder import get_embedding

# MongoDB Atlas connection URI
connection_string = "mongodb+srv://MVP_db_user:MVP_db_user@cluster0.rtgz3su.mongodb.net/vectorDB?retryWrites=true&w=majority"

try:
    client = MongoClient(connection_string, tlsCAFile=certifi.where())
    
    # Access the database
    db = client.vectorDB
    
    # Access the collection
    mdb_collection = db.dataset
    mdb_collection.create_index("id", unique=True)

    print("Successfully connected to MongoDB Atlas!")

except Exception as e:
    print(f"Error connecting to MongoDB Atlas: {e}")


def cosine_search(query,k):
    embedding_vector = get_embedding(query)
    pipeline = [
         {
            "$vectorSearch": {
            "index": "vector_cosine",
            "path": "embedding",
            "queryVector": embedding_vector,
            "numCandidates": 10,
            "limit": k
            }
        }
    ]

    results = list(mdb_collection.aggregate(pipeline))
    return results


