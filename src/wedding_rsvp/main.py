from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI(title="Wedding RSVP")

@app.get("/")
def home():
    return

rsvp_responses = []

guest_name = str
guest_email = str
guest_count = int
RSVP = bool



