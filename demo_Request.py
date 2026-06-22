'''import requests
import pandas as pd

response = requests.get("https://jsonplaceholder.typicode.com/users")
response = requests.get("https://jsonplaceholder.typicode.com/users")
info=response.json()
# print(info)

info2=pd.DataFrame(info)
print(info2)
'''

# MAKING PROGRAM OF GITHUB PROFILE ANALYZER 

import requests as req
import pandas as pd
from pprint import pprint 

def get_details(name):
        
    try:
        url = f'https://api.github.com/users/{name}'

        data=req.get(url)
        user_details=data.json()
        if data.status_code==200:
            print(f"Name : {user_details['login']}")
            print(f"Followers : {user_details['followers']}")
            print(f"Following : {user_details['following']}")
            print(f"Public repos : {user_details['public_repos']}")
            print(f"Account created : {user_details['created_at']}")
            print(f"Profile URL: {user_details['html_url']}")
            print(f"Bio: {user_details['bio']}\n\n") 
            # print(user_details)

        elif data.status_code == 404:
                print("That GitHub username does not exist.")

        url=f'https://api.github.com/users/{name}/repos'
        seerepo=input(f"Do you want to see {user_details['login']}'s repos ?\n")
        if seerepo=='yes':
            repos=req.get(url).json()
            i=0
            for repo in repos:
                if i <=5 :
                    print(f"Repo Name: {repo['name']} \n")
                    pprint(f"{repo} \n")
                    i+=1
    except req.exceptions.ConnectionError:
        print("Network error! Please check your internet connection.")

    except req.exceptions.Timeout:
        print("The request timed out. Try again later.")

while True:

    name=input("Enter your name here :\n")
    get_details(name)
    q=input("Do you wanna search about anyone else :\n")
    if q!="yes":
         print("\n' OKAY BYE '")
         break