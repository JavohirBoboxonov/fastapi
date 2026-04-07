from fastapi import FastAPI

# Aynan shu qator bo'lishi kerak:
app = FastAPI() 

@app.get("/")
def home():
    return {"status": "ishlayapti"}