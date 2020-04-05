## Semaphores
#### Updated: 5 Apr 2020 @ 1242
<sup>Updated By: Corbin Matamoros</sup>

### Definition:
A semaphore, at its most trivial definition, is a variable used by a programming to organize resource usage by processes or threads. Counting semaphores (e.g. 7 units of this resources left) are used to notify processes of the number of a resource available, and binary semaphores (available / unavailable) simply tells processes a resource is available or not. Semaphores can prevent race conditions, help solve critical section problems, and synchronize processes.

### Description
Counting semaphores have two operations that modify its state, and we will call them `wait` and `signal`. Simply put, if a process wants to access a resource monitored by the semaphore, it calls `wait`, which decrements the semaphore's current value by one. However, if that operation results in a negative semaphore value (i.e. there are no units of the resource available), the processes is restricted from access and placed in a waiting queue. On the flip side, if a process has finished using a resource, it calls `signal`, which increments the semaphore value. If the semaphore value is now one, a process in the waiting queue can exit it and begin using the resource (after calling `wait` again). It's best to maintain atomicity while calling `wait` and `signal` and performing comparisons on the semaphore. This means the increment, decrement, and compare function should all be performed without interruption, or else data might be lost or the semaphore not correctly modified. 

Note: 
### Sources
1. [Quora](https://www.quora.com/What-is-the-difference-between-an-atomic-operation-and-critical-section-in-os-Is-it-possible-to-solve-a-critical-section-problem-using-atomic-operation)
2. [Wikipedia](https://en.wikipedia.org/wiki/Semaphore_(programming))