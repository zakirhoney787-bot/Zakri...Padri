import requests as req

key="pub_f8fba1e458314dccb37ce32ec81550b4"
topic=input("Which news you wanna read ?\n")
url=f'https://newsdata.io/api/1/latest?apikey={key}&language=en&q={topic}'

data=req.get(url)

if data.status_code == 200 and "application/json" in data.headers.get("Content-Type", ""):
    news=data.json()
    Num_Titles=int(input("How many titles you want to see ?\n"))
    i,j=1,0
    for artical in news['results']:
        if Num_Titles>=i:
            print(f"Title {i:=1} : {news['results'][j]['title']}")
            print(f"Source : {news['results'][j]['link']}")
            print(f"Published date : {news['results'][j]['pubDate']}")
            print('-'*50)
            i,j=i+1,j+1
            
else:
    print(f"Error! Server sent back HTML or an error code: {data.status_code}")
    print("Your request did not proceed !\n")