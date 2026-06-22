import requests as req 
import pandas as pd
#CHALENGE 1:
# word=input("Which word's definition you want Darling ?\n")
# Response = req.get(f'https://api.dictionaryapi.dev/api/v2/entries/en/{word}')
# data=Response.json()
# print(data[0]['meanings'][0]['definitions'][0]['definition'])
# print(data)

#CHALENGE 2:
# data=req.get('https://api.github.com/this_is_garbage')
# print(data.status_code)

# CHALENGE 3:
dataofsana=req.get('https://api.github.com').json()

# for i in dataofsana:
#     if 'emojis_url' in i:
#         print("the file link found !")
    
print(url:=dataofsana['emojis_url'])
# print(req.get(url).json())
file=req.get(url).json()
files=pd.Series(file)
files.to_excel('github_emojis.xlsx')