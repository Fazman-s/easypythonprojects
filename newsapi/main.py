import requests

query = input("What news are you interested in? : ")
#Example : query = "cyber security"

api = "7f3599466bf04ada9a5b449722cfb00e"
url = f"https://newsapi.org/v2/everything?q={query}&from=2025-09-21&sortBy=publishedAt&apiKey={api}"

print(url)
r = requests.get(url)

data = r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(index+1, article["title"], article["url"])
    print("\n**********************************\n")

