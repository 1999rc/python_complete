import asyncio
import sys

import requests


@asyncio.coroutine
def init(loop,address,port):
    app=web.Application(loop=loop)
    app.router.add_route('GET','/',home)
    handler=app.make_handler()
    server=yield from loop.create_server(handler,address,port)
    return server.sockets[0].getsockname()
def main(address='123.0.0.1',port=8888):
    port=int(port)
    loop=asyncio.get_event_loop()
    host=loop.run_until_complete(int(loop,address,port))
    print(f'serving on {host}. Hit ctrl-c to stop')
    try:
        loop.run_forever()
    except KeyboardInterrupt:
        pass 
    print('server shutting down.')
    loop.close()
if __name__=='__main__':
    main(*sys.argv[1:])
def home(request):
    query=requests.GET('query','').strip()
    print(f'Query: {query}')
    if query:
        descriptions=list(index.find_descriptions(query))
        res='\n'.join(ROW_TPL.format(**vars(descr))
                      for descr in descriptions)
        msg=index.status(query,len(descriptions))
    else:
        descriptions=[]
        res=''
        msg='Enter words describing characters.'
    html=teplate.format(query=query,result=res,message=msg)
    print(f'Sending {len(descriptions)} results.')
    return web.Response(contetn_type=CONTENT_TYPE,text=html)