import time

start_wall, start_cpu = time.perf_counter(), time.process_time()
time.sleep(0.3)
wall, cpu = time.perf_counter() - start_wall, time.process_time() - start_cpu
print("waiting shows up in wall time:", wall >= 0.29)
print("waiting shows up in CPU time: ", cpu >= 0.1)
