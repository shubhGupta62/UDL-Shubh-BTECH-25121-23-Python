# Analysis Questions

# 1. Why can't 2850 fit in one byte? What is the maximum value a single byte can hold, and why?

One byte has 8 bits. The biggest value it can store is 255.
If all 8 bits are 1:
11111111 = 255
2850 is much bigger than 255, so it cannot fit in one byte. That is why we split it into two parts.

# 2. For value = 2850, show step-by-step what “value >> 8” and “value & 0xFF” give you.
For value 2850:
value >> 8 gives the high part of the number.
2850 >> 8 = 11
value & 0xFF gives the low part of the number.
2850 & 0xFF = 34
So after encoding:
High = 11
Low = 34

# 3. Explain what “(high << 8) | low” do during decoding. How do they reverse what encode() did?
(high << 8) moves the high value back to its original place
Then | low joins both values together again.

Eg.
(11 << 8) | 34 = 2850

This gives the original number back after splitting.


# 4. What is the difference between a running average of the last 10 values and the total average of all values so far? Why does it matter for live data?

Running average uses only the latest 10 values.
Total average uses all values from start.
Running average changes faster and helps in checking recent sensor changes.
Total average changes slowly because old values are also included.

# 5. Why use queue.Queue between threads instead of a plain Python list?

queue.Queue is safer for threads.
One thread can add data and another thread can remove data without problems.
A normal list can create issues if both threads use it at the same time.