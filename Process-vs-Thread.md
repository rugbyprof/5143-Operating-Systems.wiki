#### Updated: 5 April 2020 @ 0214
<sup>Updated By: Ben Diekhoff</sup>

## Process vs Thread
<img src="https://cs2.msutexas.edu/~opsysuser/images/ProcessThread_intro.jpg" width = 600>


A [process](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Processes) is an instance of a running program. A process contains it's code, data and heap section files in it's memory space. It also contains one or more threads. 
A [thread](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Threads) is a basic unit of execution in a process.  Multiple threads in the same process share the same memory space, but each thread has it's own register values and stack. You can't have a process without a thread and vice versa.
A process can contain multiple threads. This is known as multi-threading. Multi-threading can provide significant performance boosts because the threads can potentially run simultaneously over several cores. Even single-core processors benefit from multi-threading.

## Context Switching
<img src="https://cs2.msutexas.edu/~opsysuser/images/ProcessThread_switch.png" width="600">


The largest difference between threads and processes is that processes cannot share the same memory space, but threads do. This makes a huge difference in the amount of time spent context switching. When the processor switches from process1 to process2, it has to load the process' memory space, and change register states. Eventually the processor will have a lot of process1's data in its caches, which are quick to access. Before it switches back to process 2, it has to store all of process1's data. When it switches back to process2, it has to load a new memory space, and most of the data in the cache will be data for process1, meaning it will have to fetch data from memory, which takes much longer than fetching from the cache. 
Since threads share the same memory space, the processor only needs to load the thread's register and stack. This translates to way fewer cache misses and lower context switch times. 

## Communication
Because threads share the same memory space, inter-thread communication is much faster than inter-process communication. 

## Resource usage
<img src="https://cs2.msutexas.edu/~opsysuser/images/ProcessThread_browser.png" width="600">

When computer resources are low, processes are more efficient than threads. This is because the operating system can give an idle process less priority. The OS can't give a thread lower priority. Some web browsers open new tabs as a new process. This allows idle tabs to use less resources and more demanding tabs to use more, instead of each tab receiving equal resources, whether it's being used or not.
When the computer has plentiful resources, however, processes user more resources than threads.

## Responsiveness
Threads allow for greater programs responsiveness when a process has multiple tasks to perform independently. For example, a thread in a video game can block for user input, while another thread performs calculations.

## Race conditions and fragility
<img src="https://cs2.msutexas.edu/~opsysuser/images/AtomicOps_race2.jpg" >

Because threads share and perform operations on the same data, race conditions can occur. An example of a race condition is where one thread checks if a value is x, and if so, performs an operation on it. But between the check and the operation, another thread changes the variable's value, resulting in indeterminate results.
Another downside to sharing data is that if one thread fails, the entire process fails. For example, A browser that creates a new thread for each tab will become unresponsive if one tab crashes. But a browser that creates a new process for each tab will still run smoothly, aside from the single failed tab.



