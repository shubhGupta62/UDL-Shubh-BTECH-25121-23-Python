import threading
import queue
import random
import time
from collections import deque


# function to split value
def encode(value):

    high = value >> 8
    low = value & 0xFF

    return high, low


# function to join value 
def decode(high, low):

    value = (high << 8) | low

    return value


# queue used 
data_queue = queue.Queue()

# list for last 10 values
last_values = deque(maxlen=10)

# variables used 
total_values = 0
total_sum = 0
warning_count = 0

# variable to stop threads
running = True


# sensor thread
def sensor():

    while running:

        # random sensor value
        value = random.randint(0, 4095)

        # encode value
        high, low = encode(value)

        # send data to queue
        data_queue.put((high, low))

        # wait 100 ms
        time.sleep(0.1)


# monitor thread
def monitor():

    global total_values
    global total_sum
    global warning_count

    while running or not data_queue.empty():

        try:
            high, low = data_queue.get(timeout=1)      
            value = decode(high, low)
            last_values.append(value)
            total_values += 1
            total_sum += value

            # find running average
            running_avg = sum(last_values) / len(last_values)

            # print warning if average is high
            if running_avg > 3000:

                warning_count += 1

                print("WARNING: Running avg =", round(running_avg, 1), "- too high!")

            # print warning if average is low
            elif running_avg < 500:

                warning_count += 1

                print("WARNING: Running avg =", round(running_avg, 1), "- too low!")

            # print current value
            print("Received Value:", value, "| Running Avg:", round(running_avg, 1))

        except queue.Empty:
            pass

sensor_thread = threading.Thread(target=sensor)

monitor_thread = threading.Thread(target=monitor)

# start threads
sensor_thread.start()

monitor_thread.start()

# run for 20 seconds
time.sleep(20)

# stop program
running = False

# wait for threads to finish
sensor_thread.join()

monitor_thread.join()

# calculate overall average
overall_average = total_sum / total_values

# final output
print("\nFinal Report")
print("Total values received:", total_values)
print("Overall average:", round(overall_average, 1))
print("Threshold warnings:", warning_count)