import fastapi

# khoi tao ung dung
app = fastapi.FastAPI()

@app.get("/")
async def root() :
    return{"message": "Hello World"}
    


