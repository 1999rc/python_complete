import asyncio

import Result
import save_flag


@asyncio.coroutine
def http_get(url):
    res=yield from aiohttp.request('GET',url)
    if res.status==200:
        ctype=res.header.get('Content-type','').lower()
        if 'json'in ctype or url.endswith('json'):
            data=yield from res.json()
        else:
            data=yield from res.resd()
        return data 
    elif res.status ==404:
        raise web.HTTNoFound()
    else:
        raise aiohttp.errors.HttpProcessingError(
            code=res.status,message=res.reason,
            header=res.header
        )
@asyncio.coroutine 
def get_country(base_url,cc):
    url=f'{base_url}/{cc.lower()}/metadata.json'
    #url='{}/{cc}/metadata.json'.format(base_url,cc=cc.lower())
    metadata=yield from http_get(url)
    return metadata['country']
@asyncio.coroutine 
def get_flag(base_url,cc):
    url=f'{cc}/{cc.lower()}.gif'
    #url='{}/{cc}/{cc}.gif'.format(base_url,cc=cc.lower())
    return (yield from http_get(url))
@asyncio.coroutine 
def download_flag(cc,base_url,semaphore,verbose):
    try:
        with (yield from semaphore):
            image=yield from get_flag(base_url,cc)
        with (yield from semaphore):
            country=yield from get_country(base_url,cc)
    except Exception as exc:
        raise FetchError(cc)from exc 
    else:
        country=country.replace(' ','_')
        filename=f'{country}-{cc}.gif'
        loop=asyncio.get_event_loop()
        loop.run_in_executor(None,save_flag,image,filename)
        msg='ok'
    if verbose and msg:
        print(cc,msg)
    return Result(status,cc)