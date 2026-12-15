from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI(title="Wedding RSVP Form")  # Utilizing FastAPI for wedding RSVP form

rsvp_responses = []  # Stores submitted RSVP dictionaries in memory


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <body style="background-color: #fdf8f5; font-family: 'Georgia', serif; color: #3b3330; margin: 0; padding: 40px 16px;">
            <h1>Wedding RSVP Form</h1>
            <p>Please give me your response for our wedding below.</p>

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
                    <select name="RSVP">
                        <option value="True">Yes</option>
                        <option value="False">No</option>
                    </select>
                </p>
                <button type="submit">Send RSVP</button>
            </form>
        </body>
    </html>
    """


@app.post("/submit", response_class=HTMLResponse)
def guest_cofirmation_page(  # data type for each field in the form
    guest_name: str = Form(...),
    guest_email: str = Form(...),
    guest_count: int = Form(...),
    RSVP: bool = Form(...),
):
    rsvp_responses.append(
        {
            "name": guest_name,
            "email": guest_email,
            "count": guest_count,
            "attending": RSVP,
        }
    )

    return f"""
    <html>
        <body style="background-color: #fdf8f5; font-family: 'Georgia', serif; color: #3b3330; margin: 0; padding: 40px 16px;">
            <h1>Thank you for your response, {guest_name}!</h1>
            <p>Please confirm the following information below:</p>
            <ul>
                <li><strong>Name:</strong> {guest_name}</li>
                <li><strong>Email:</strong> {guest_email}</li>
                <li><strong>Number of Guests:</strong> {guest_count}</li>
                <li><strong>Attending:</strong> {RSVP}</li>
            </ul>
            <p style="margin-top: 20px;">
                <a href="/">Go back to form</a> &nbsp;|&nbsp;
                <a href="/responses">View responses</a>
            </p>
        </body>
    </html>
    """


@app.get("/responses", response_class=HTMLResponse)
def view_responses():
    yes_count = 0
    no_count = 0
    total_guests = 0
    guest_rows_html = ""

    for response in rsvp_responses:
        if response["attending"]:
            status_text = "Yes"
            yes_count += 1
            total_guests += response["count"]
        else:
            status_text = "No"
            no_count += 1

        guest_rows_html += f"""
        <tr style="border-bottom: 1px solid #efe6dd;">
            <td style="padding: 12px;">{response["name"]}</td>
            <td style="padding: 12px;">{response["email"]}</td>
            <td style="padding: 12px;">{response["count"]}</td>
            <td style="padding: 12px;">{status_text}</td>
        </tr>
        """

    if not rsvp_responses:
        guest_rows_html = """
        <tr>
            <td colspan="4" style="padding: 20px; text-align: center; color: #6e625c; font-style: italic;">
                No RSVPs submitted yet.
            </td>
        </tr>
        """

    return f"""
    <html>
        <head>
            <title>Wedding RSVP Guest List</title>
        </head>
        <body style="background-color: #fdf8f5; font-family: 'Georgia', serif; color: #3b3330; margin: 0; padding: 40px 16px;">
            <div style="max-width: 720px; margin: 0 auto; background: #ffffff; padding: 40px 32px; border-radius: 12px; border: 1px solid #e6d5c3; box-shadow: 0 8px 24px rgba(59, 51, 48, 0.08);">
                <div style="text-align: center; border-bottom: 1px solid #e6d5c3; padding-bottom: 20px; margin-bottom: 24px;">
                    <p style="text-transform: uppercase; letter-spacing: 3px; font-size: 11px; color: #9c7a54; margin: 0 0 8px;">Guest Summary</p>
                    <h1 style="font-size: 28px; font-weight: normal; margin: 0 0 10px; color: #2c2421;">Wedding RSVP Responses</h1>
                    <p style="font-style: italic; font-size: 15px; color: #6e625c; margin: 0;">
                        Attending (Yes): <strong>{yes_count}</strong> &nbsp;|&nbsp;
                        Declined (No): <strong>{no_count}</strong> &nbsp;|&nbsp;
                        Total Guests: <strong>{total_guests}</strong>
                    </p>
                </div>

                <table style="width: 100%; border-collapse: collapse; margin-bottom: 28px; font-size: 14px;">
                    <thead>
                        <tr style="background-color: #faf5f0; border-bottom: 2px solid #e6d5c3; text-align: left; color: #5c504a;">
                            <th style="padding: 12px;">Guest Name</th>
                            <th style="padding: 12px;">Email</th>
                            <th style="padding: 12px;">Party Size</th>
                            <th style="padding: 12px;">Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {guest_rows_html}
                    </tbody>
                </table>

                <div style="text-align: center;">
                    <a href="/" style="display: inline-block; text-decoration: none; color: #8c6d4f; border: 1px solid #8c6d4f; padding: 10px 22px; border-radius: 6px; font-size: 14px;">
                        Back to RSVP Form
                    </a>
                </div>
            </div>
        </body>
    </html>
    """