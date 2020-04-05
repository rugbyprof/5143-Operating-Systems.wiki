## Atomic Operations
An atomic operation is an operation that is guaranteed to be completed without being interrupted. On a single core CPU, any operation that occurs between interrupts is an atomic operation. With multi-threaded processes, atomic operations are vital in preventing indeterminate results caused by [race conditions](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Critical-Section-Problem). With atomic operations, developers can implement [locks](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Mutual-Exclusion), and [semaphores](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Semaphores).

## Race conditions
Race conditions occur when multiple threads in a process change the value of a piece of shared data at or near the same time. The data that's modified in the race condition is called the [critical section](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Critical-Section-Problem) In the first two runs in the picture below, each thread was able to run without interruption. So while the results differ from run to run, they are still correct.  
<img src="https://cs2.msutexas.edu/~opsysuser/images/AtomicOps_race1.jpg" >
  
In the third run, pictured below, thread 1 was interrupted before it was completed, and thread 2 correctly modifies the variable. But when the CPU switched back to complete thread 1, it still had 5 as the value of Y, and produced an incorrect result.

<img src="https://cs2.msutexas.edu/~opsysuser/images/AtomicOps_race2.jpg" >

## Atomicity
In the context of an atomic operation, atomic means the operation either executes without interrupt, or doesn't execute at all. An atomic operation doesn't have a "partially executed" state. A simple example of an atomic operation is load or store instruction. In a broader context, several operations can be grouped together atomically. This is referred to as an atomic transaction. An atomic transaction is implemented with lock, monitors, mutexes, and semaphores, which are in turn implemented with atomic operations

## Types of atomic operations
Atomic operations are faster than implementing atomic transactions, they have the disadvantage of only executing a small set of operations. Atomic operations vary from processor to processor, but the table below from Intel's website shows the basic operations.
<img src="https://cs2.msutexas.edu/~opsysuser/images/AtomicOps_list.jpg" >


#### Updated: 4 Apr 2020 @ 1618
<sup>Updated By: Ben Diekhoff</sup>