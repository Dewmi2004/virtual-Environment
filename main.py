import numpy as n
import requests as r

print('this is my new project')
print('nunpy')
print(n.abs(-2))
print ('requests')
response = r.get('https://jsonplaceholder.typicode.com/todos/1')
print(response.json())