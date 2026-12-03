import asyncio

import aiohttp
from aiohttp import web

from flags2_common import HTTPStatus, Result, save_flag

Defeault_concure_req=5 
Max_concure_req=1000
class FetchError(Exception):
    def __init__(self,country_code):
        self.country_code=country_code
@asyncio.coroutine
def get_flag(base_url,cc):
 url='{}/{cc}/{cc}.gif'.format(base_url,cc=cc.lower())
 resp=yield from aiohttp.requests('GET',url)
 if resp.status==200:
    image=yield from resp.read()
    return image 
 elif resp.status==404:
    raise web.HTTPNotFound()
 else:
    raise aiohttp.HttpProcessingError(
       code=resp.status,message=resp.reason,
       headers=resp.headers
    )
@asyncio.coroutine
def download_one(cc,base_url,semaphore,verbose):
   try:
      with(yield from semaphore):
         image=yield from get_flag(base_url,cc)
   except web.HTTNotFound:
      status=HTTPStatus.not_found
      msg='not found'
   except Exception as exc:
      raise FetchError(cc)from exc 
   else:
      save_flag(image,cc.lower()+'.gif')
      msg='ok'
   if verbose and msg:
      print(cc,msg)
   return Result(status,cc)
