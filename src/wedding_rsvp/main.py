from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI(title="Wedding RSVP Form")

rsvp_responses = []

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <body style="font-family: sans-serif; max-width: 450px; margin: 40px auto;">
            <h1>Wedding RSVP</h1>
            <p>Please fill out your details below:</p>

            <!-- action="/submit" tells the browser WHERE to send the form data -->
            <!-- method="post" tells the browser to SEND data (instead of just viewing a page) -->
            <form action="/submit" method="post">
                <p>
                    <label>Full Name:</label><br>
                    <input type="text" name="guest_name" required>
                </p>
                <p>
                    <label>Email Address:</label><br>
                    <input type="email" name="guest_email" required>
                </p>
                <p>
                    <label>Number of Guests:</label><br>
                    <input type="number" name="guest_count" value="1" min="0" max="10" required>
                </p>
                <p>
                    <label>Will you attend?</label><br>
                    <select name="rsvp">
                        <option value="True">Yes, I'll be there!</option>
                        <option value="False">No, I can't make it.</option>
                    </select>
                </p>
                <button type="submit">Send RSVP</button>
            </form>
        </body>
    </html>
    """



