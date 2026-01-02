import requests
from send_email import send_email

topic = "Tesla"
api_key = "60fdc97585f64fa2a8f3d097713e8345"
url =(
    "https://newsapi.org/v2/everything?"
    f"q={topic}&"
    "sortBy=publishedAt&apiKey=60fdc97585f64fa2a8f3d097713e8345&language=en"
)

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = (
                "Subject : Today's news\n"
                + article["title"] + "\n"
                + (article["description"] or "") + "\n"
                + article["url"] + "\n\n"
)
send_email(
    message=body,
    receiver="harshithac2012@gmail.com"
)