## Deadlock
#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: Whoever Authored Page</sup>
### Deadlock
Deadlock is a situation where a set of processes are blocked because each process is
holding a resource and waiting for another resource acquired by some other process.
resources allocated to a process are not preemptable; this means that once a resource
has been allocated to a process, there is no simple mechanism by which the system
can take the resource back from the process unless the process voluntarily gives it up
or the system administrator kills the process. This can lead to a situation
called deadlock. A set of processes or threads is deadlocked when each process or
thread is waiting for a resource to be freed which is controlled by another process.

For example, in the below diagram, Process 1 is holding Resource 1 and waiting for
resource 2 which is acquired by process 2, and process 2 is waiting for resource 1.

![image of deadlock](https://cs2.msutexas.edu/~opsysuser/images/deadlock.png)

#### Deadlock can arise if following four conditions hold simultaneously (Necessary
Conditions)
##### Mutual Exclusion: One or more than one resource are non-sharable (Only one
process can use at a time)
##### Hold and Wait: A process is holding at least one resource and waiting for resources.
##### No Preemption: A resource cannot be taken from a process unless the process
releases the resource.
##### Circular Wait: A set of processes are waiting for each other in.f 

#### Methods for handling deadlock
There are three ways to handle deadlock
1) Deadlock prevention or avoidance: The idea is to not let the system into deadlock state.
One can zoom into each category individually, Prevention is done by negating one of above mentioned necessary conditions for deadlock.
Avoidance is kind of futuristic in nature. By using strategy of “Avoidance”, we have to make an assumption. We need to ensure that all information about resources which process WILL need are known to us prior to execution of the process. We use Banker’s algorithm (Which is in-turn a gift from Dijkstra) in order to avoid deadlock.
2) Deadlock detection and recovery: Let deadlock occur, then do preemption to handle it once occurred.
3) Ignore the problem all together: If deadlock is very rare, then let it happen and reboot the system. This is the approach that both Windows and UNIX take.


