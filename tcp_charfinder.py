import asyncio
import sys
from charfinder import UnicodeNameIndex
CRLF=b'\r\n'
PROMPT=b'?>'
index=UnicodeNameIndex()
@asyncio.coroutine
def handler_queries(reader,writer):
    while True:
        writer.write(PROMPT)
        yield from writer.drain()
        data=yield from reader.readline()
        try:
            query=data.decode().strip()
        except UnicodeDecodeError:
            query='\x00'
        client=writer.get_extra_info('peername')
        print(f'Received from:{client}:{query}')
        if query:
            if ord(query[:1])<32:
                break
            lines=list(index)

def main(address='127.0.0.1',port=2323):
    port=int(port)
    loop=asyncio.get_event_loop()
    server_coro=asyncio.start_server(handler_queries,address,port,loop=loop)
    server=loop.run_until_complete(server_coro)
    host=server.sockets[0].getsockname()
    print(f'Serving on: {host}. Hit ctrl-c to stop')
    try:
        loop.run_forever()
    except KeyboardInterrupt:
        pass 
    print('Server shutting down')
    server.close()
    loop.run_until_complete(server.wait_closed())
    loop.close()
if __name__=='__main__':
    main(*sys.argv[1:])