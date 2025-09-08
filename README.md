# MVP_Finetuned_RAG

## How to start the application
- Run the `docker compuse up --build -d` command in the root dir. 

## Link for Postman Collection 
- https://planetary-space-5875293.postman.co/workspace/Curious-Attaboy's-Workspace~bd95ca27-07f0-465b-8771-75299e60b900/collection/48250345-ba924723-63db-4e37-9046-9f0bf1fb0fce?action=share&source=copy-link&creator=48250345
## API structure

- http://localhost:8000/embed
    - Method = POST
    - Input type : JSON { "id": id(str), "text": text(str)}
    - Return type: JSON { "id": id(str), "embedding": embedding(float[])}
    - Note: the id field id unique so incase of repeated id duplicate key error will be returned

- http://localhost:8000/bulk_embed
    - Method = POST
    - Input type : JSON [{ "id": id(str), "text": text(str)},{ "id": id(str), "text": text(str)}, ...]
    - Return type: JSON [{ "id": id(str), "embedding": embedding(float[])}, { "id": id(str), "embedding": embedding(float[])}, ...]
    - Note: the id field id unique so incase of repeated id duplicate key error will be returned

- http://localhost:3000/chat
    - Method = POST
    - Input type : JSON { "user_id": id(str), "query": text(str), "k": k(int)}
    - Return type: JSON { "answer": answer(str), "source_docs": source_docs(str), "timing_ms": timing_ms(float) }
