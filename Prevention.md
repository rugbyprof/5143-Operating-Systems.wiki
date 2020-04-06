## Prevention
#### Updated: 6 Apr 2020 @ 0230
<sup>Updated By: Corbin Matamoros</sup>

### Mutual Exclusion
Mutual exclusion cannot be disallowed. Mutual exclusion is necessary if resources require it (say, for use in process critical sections). One can implement semaphores to avoid deadlock, but removing mutual exclusion is out of the question. 

### Hold and Wait
A process can be told to wait until all the resources it needs free up, however this is extremely inefficient. A process might not know ahead of time what resources it will need; a process could proceed with execution with fewer resources than required; and resources might be reserved for much longer than preferred while they wait for the reserver process to gather all resources and run. 

### No Preemption
This condition can be prevented if processes - who are searching for resources and denied them - release their hold on their original resources, requiring them to request them again. Also, the OS can command a process to release its resources if another process requests one it has (this only works if all processes have different priorities). Of course, these strategies work for resources whose states can be easily saved and restored (like the processor during interrupts). 

### Circular Wait
This can be prevented if all resources of a certain type may only be accessed in order. For example, an array 'A' has 10 data elements, and processes are free to traverse 'A' from the top to the bottom or vice versa. Process 1 needs elements 4 and 5 and starting from the bottom, reached 4. Meanwhile process 2 came from the top and needs 5 and 4. It reaches 5. At this point, the two stand deadlocked; Process 1 needs the 5 process 2 has, and process 2 needs the 4. If we want to prevent this circular wait condition, we institute a rule that says processes can only access 'A's data elements by traversing bottom to top. 