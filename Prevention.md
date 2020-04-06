## Prevention
#### Updated: 6 Apr 2020 @ 0230
<sup>Updated By: Corbin Matamoros</sup>

### Definition
Deadlock can be prevented if the four conditions sufficient to cause deadlock are eliminated, i.e. **Mutual Exclusion**, **No Preemption**, **Hold and Wait**, and **Circular wait**.

**Figure 1 - Deadlock Example with Cars**

<img src="https://cs2.msutexas.edu/~opsysuser/images/deadlockcars.png" width="600" alt="Figure 1 - Deadlock Example with Cars">

### Mutual Exclusion
Mutual exclusion cannot be disallowed. Mutual exclusion is necessary if resources require it (say, for use in process critical sections). One can implement semaphores to avoid deadlock, but removing mutual exclusion is out of the question. 

### Hold and Wait
A process can be told to wait until all the resources it needs free up, however this is extremely inefficient. A process might not know ahead of time what resources it will need; a process could proceed with execution with fewer resources than required; and resources might be reserved for much longer than preferred while they wait for the reserver process to gather all resources and run. 

### No Preemption
This condition can be prevented if processes - who are searching for resources and denied them - release their hold on their original resources, requiring them to request them again. Also, the OS can command a process to release its resources if another process requests one it has (this only works if all processes have different priorities). Of course, these strategies work for resources whose states can be easily saved and restored (like the processor during interrupts). 

### Circular Wait
This can be prevented if all resources of a certain type may only be accessed in order. For example, an array 'A' has 10 data elements, and processes are free to traverse 'A' from the top to the bottom or vice versa. Process 1 needs elements 4 and 5 and starting from the bottom, reached 4. Meanwhile process 2 came from the top and needs 5 and 4. It reaches 5. At this point, the two stand deadlocked; Process 1 needs the 5 process 2 has, and process 2 needs the 4. If we want to prevent this circular wait condition, we institute a rule that says processes can only access 'A's data elements by traversing bottom to top. 

**Figure 2 - Circular Wait**

<img src="https://cs2.msutexas.edu/~opsysuser/images/circularwait.png" width="600" alt="Figure 2 - Circular Wait">

The following gif and quote is from source [3] and licensed under [Creative Commons Attribution-Share Alike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/deed.en):

**Figure 3 - Deadlock example with resolution and prevention measures (creator: [Abacoo](https://commons.wikimedia.org/wiki/File:Avoiding_deadlock.gif))**

<img src="https://cs2.msutexas.edu/~opsysuser/images/Avoiding_deadlock.gif" width="400" alt="Figure 3 - Deadlock example with resolution and prevention measures">

> (A) Two processes competing for one resource, following a first-come, first-served policy. 
> (B) Deadlock occurs when both processes lock the resource simultaneously. 
> (C) The deadlock can be resolved by breaking the symmetry of the locks. 
> (D) The deadlock can be prevented by breaking the symmetry of the locking mechanism.

1. [Operating Systems: Internals and Design Principles by William Stallings, 7th edition (Figure 1 from here)](https://www.pearson.com/us/higher-education/product/Stallings-Operating-Systems-Internals-and-Design-Principles-7th-Edition/9780132309981.html)
2. [Geeks for Geeks (Figure 2 from here)](https://www.geeksforgeeks.org/introduction-of-deadlock-in-operating-system/)
3. [Wikipedia (Figure 3 from here)](https://en.wikipedia.org/wiki/Deadlock)