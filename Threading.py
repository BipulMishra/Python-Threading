# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# do_something()
 

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')


# ------------------------

# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# do_something()
# do_something()

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# ------------------------

# import threading
# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# t1 = threading.Thread(target=do_something)
 

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------
# import threading
# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# t1 = threading.Thread(target=do_something)
# t2 = threading.Thread(target=do_something)

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import threading
# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# t1 = threading.Thread(target=do_something)
# t2 = threading.Thread(target=do_something)

# t1.start()
# t2.start()

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import threading
# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# t1 = threading.Thread(target=do_something)
# t2 = threading.Thread(target=do_something)

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import threading
# import time 
# start=time.perf_counter()

# def do_something():
#     print('Sleeping 1 second...')
#     time.sleep(1)
#     print('Done Sleeping...')

# t1 = threading.Thread(target=do_something)
# t2 = threading.Thread(target=do_something)

# threads = []
# for _ in range(10):
#     t = threading.Thread(target=do_something)
#     t.start()
#     threads.append(t)

# for thread in threads:
#     thread.join()

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import threading
# import time 
# start=time.perf_counter()

# def do_something(seconds):
#     print(f'Sleeping {seconds} second(s)...')
#     time.sleep(seconds)
#     print('Done Sleeping...')

# t1 = threading.Thread(target=do_something)
# t2 = threading.Thread(target=do_something)

# threads = []
# for _ in range(10):
#     t = threading.Thread(target=do_something, args=[1.5])
#     t.start()
#     threads.append(t)

# for thread in threads:
#     thread.join()

# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import concurrent.futures
# import time 
# start=time.perf_counter()

# def do_something(seconds):
#     print(f'Sleeping {seconds} second(s)...')
#     time.sleep(seconds)
#     return 'Done Sleeping...'

# with concurrent.futures.ThreadPoolExecutor() as executor:
#     f1 = executor.submit(do_something,1)
#     f2 = executor.submit(do_something,1)
#     print(f1.result())
#     print(f2.result())


# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import concurrent.futures
# import time 
# start=time.perf_counter()

# def do_something(seconds):
#     print(f'Sleeping {seconds} second(s)...')
#     time.sleep(seconds)
#     return 'Done Sleeping...'

# with concurrent.futures.ThreadPoolExecutor() as executor:
    
#     results = [executor.submit(do_something,1) for _ in range(10)]
#     for f in concurrent.futures.as_completed(results):
#         print(f.result())


# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')

# -------------------------

# import concurrent.futures
# import time 
# start=time.perf_counter()

# def do_something(seconds):
#     print(f'Sleeping {seconds} second(s)...')
#     time.sleep(seconds)
#     return f'Done Sleeping...{seconds}'

# with concurrent.futures.ThreadPoolExecutor() as executor:
#     secs=[5,4,3,2,1]
#     results = [executor.submit(do_something,sec) for sec in secs]
#     for f in concurrent.futures.as_completed(results):
#         print(f.result())


# finish=time.perf_counter()

# print(f'Finished in {round(finish-start,2)} second(s)')


# -------------------------

import concurrent.futures
import time 
start=time.perf_counter()

def do_something(seconds):
    print(f'Sleeping {seconds} second(s)...')
    time.sleep(seconds)
    return f'Done Sleeping...{seconds}'

with concurrent.futures.ThreadPoolExecutor() as executor:
    secs=[5,4,3,2,1]
    results = executor.map(do_something,secs)
    # for result in results:
    #     print(result)


finish=time.perf_counter()

print(f'Finished in {round(finish-start,2)} second(s)')