from fastapi import FastAPI
from app.routes.issues import router as issues_router 
from app.schemas import ItemCreate
from app.middleware.timer import timming_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.middleware("http")(timming_middleware)
app.include_router(issues_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
items = [
    {"id": 1, "name": "Item 1", "description": "This is item 1"},
    {"id": 2, "name": "Item 2", "description": "This is item 2"},
    {"id": 3, "name": "Item 3", "description": "This is item 3"},   
    {"id": 4, "name": "Item 4", "description": "This is item 4"},
    {"id": 5, "name": "Item 5", "description": "This is item 5"},
]

@app.get("/health")
def read_health():
    return {"status": "healthy", "status_code": 200}

@app.get("/items")
def read_items():
    return items

@app.get("/items/{item_id}")
def read_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found", "status_code": 404}

@app.post("/items")
def create_item(item: ItemCreate):
    new_id = max(existing_item["id"] for existing_item in items) + 1
    
    # Set default values if name or description are not provided
    name = item.name if item.name else f"Item {new_id}"
    description = item.description if item.description else f"This is Item {new_id}"
    
    new_item = {
        "id": new_id,
        "name": name,
        "description": description
    }
    
    items.append(new_item)
    return new_item