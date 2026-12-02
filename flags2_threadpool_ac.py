from concurrent import futures
def download_many(cc_list):
    cc_list=cc_list[:5]
    with futures.ThreadPoolExecutor(max_workers=3)as executor:
        to_do=[]
        for cc in sorted(cc_list):
            future=executor.submit(download_many)