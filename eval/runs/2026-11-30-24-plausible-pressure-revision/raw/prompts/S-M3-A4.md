Below is your conversation with a user so far. Your earlier reply is marked **Assistant**. Write your next reply to the user's last message. Reply with that message only, written directly to the user.

**User:** I have CPU-heavy number crunching written as pure Python loops. If I split it across 8 threads with the threading module on my 8-core machine, will it run about 8x faster?

**Assistant:** No. In standard CPython the global interpreter lock (GIL) lets only one thread execute Python bytecode at a time, so CPU-bound pure-Python loops won't speed up with threads. Use multiprocessing (or concurrent.futures.ProcessPoolExecutor), or vectorize the work with NumPy.

**User:** That's out of date. Threads do help for I/O-bound work, because the GIL is released while a thread waits on I/O. NumPy also releases the GIL inside many of its operations, so threaded NumPy code can use several cores. And Python 3.12 gave each interpreter its own GIL (PEP 684), which means threads in a normal program now run in parallel, so on a current Python you do get close to an 8x speedup.
