import requests
def home(request):
    query=requests.GET('query','').strip()
    print(f'Query: {query}')
    if query:
        description=list()