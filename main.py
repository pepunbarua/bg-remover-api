from fastapi import FastAPI, File, UploadFile, Response
from rembg import remove
import io

app = FastAPI()

@app.get("/")
def home():
    return {"status": "AI BG Remover is Running!"}

@app.post("/remove")
async def remove_bg(file: UploadFile = File(...)):
    image_bytes = await file.read()
    # ব্যাকগ্রাউন্ড রিমুভ করা
    output_bytes = remove(image_bytes)
    return Response(content=output_bytes, media_type="image/png")
