from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from logic import engine

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/analyze")
async def analyze(city: str, item: str):
    return engine.get_disposal_info(city, item)
@app.get("/search-suggestions")
def search_suggestions(q: str = ""):
   
    all_items = list(engine.category_map.keys())
    
  
    rules_items = [rule["waste"] for rule in engine._load_data()["rules"] if not rule["waste"].startswith("generic_")]
    
   
    combined = list(set(all_items + rules_items))
    matches = [i for i in combined if q.lower() in i.lower()]
    
    return matches[:10] 