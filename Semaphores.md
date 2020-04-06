## Semaphores
#### Updated: 6 Apr 2020 @ 0134
<sup>Updated By: Corbin Matamoros</sup>

### Definition:
A semaphore, at its most trivial definition, is a variable used by a program to handle process synchronization. Counting semaphores restrict the number of process based on its value, and binary semaphores (available / unavailable) can simply tell processes a resource is available or not. Semaphores can prevent race conditions and help solve critical section problems.

### Description
#### Mutual exclusion with counting and binary semaphores
Counting semaphores have two operations that modify its state, and we will call them `wait` and `signal`. Simply put, if a process wants to access a resource monitored by the semaphore or run its critical section (a part of a process that must not be interrupted), it calls `wait` on the semaphore, which decrements the semaphore's current value by one. However, if that operation results in a negative semaphore value, the process is restricted from resource access or from running and placed in a waiting queue. On the flip side, if a process has finished running or using a resource, it calls `signal` on the semaphore, which increments the semaphore value. A process in the waiting queue can exit it and begin running or using the resource (after calling `wait` again, decrementing the semaphore). The semaphore can continue to be decremented for as many processes that call `wait`. It's best to maintain atomicity while calling `wait` and `signal` and performing comparisons on the semaphore. This means the increment, decrement, and initialize functions should all be performed without interruption, or else the semaphore might not be correctly modified. In the Figure 1, `semWait` and `semSignal` mean the same as `wait` and `signal`, respectively.

**Figure 1 - Mutual Exclusion Code Example**

<img src="https://cs2.msutexas.edu/~opsysuser/images/mutualex.png" width="600" alt="Figure 1 - Mutual Exclusion Code Example">


**Figure 2 - Processes Accessing Shared Data Guarded by a Counting Semaphore**

<img src="https://cs2.msutexas.edu/~opsysuser/images/semaphore.png" width="600" alt="Figure 2 - Processes Accessing Shared Data Guarded by a Counting Semaphore">

A binary semaphore is much simpler to implement than a counting semaphore. However, they both are implemented with a queue that stores processes waiting to run. If the semaphore value is 1, the process that first calls `wait` gets to be the first run (the semaphore value decrementing to 0). All processes that call `wait` on the semaphore while its value is zero will be blocked and placed in the queue. Once a process calls `signal`, the queue is checked for any blocked processes. If one exists, the blocked process is allowed to run and the semaphore stays zero. If not, the semaphore is incremented. 

Note: Semaphores can be implemented in hardware or firmware. A **race condition** between processes occurs when what is read or written to or from memory depends on the order of instructions executed within the individual processes. This could happen if process 1 and 2 are both writing to global variable 'a' (whoever runs the slowest ends up determining the final value of 'a') and if process 1 is performing `a = b + c` while process 2 is performing `b = 1 + 2` (the value of a could be different if process 2 updates b before process 1 finishes). 

### Sources
1. [Quora](https://www.quora.com/What-is-the-difference-between-an-atomic-operation-and-critical-section-in-os-Is-it-possible-to-solve-a-critical-section-problem-using-atomic-operation)
2. [Wikipedia](https://en.wikipedia.org/wiki/Semaphore_(programming))
3. [Operating Systems: Internals and Design Principles by William Stallings, 7th edition (images from here)](https://www.pearson.com/us/higher-education/product/Stallings-Operating-Systems-Internals-and-Design-Principles-7th-Edition/9780132309981.html)