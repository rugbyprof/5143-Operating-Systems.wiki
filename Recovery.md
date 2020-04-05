## Recovery
#### Updated: 4 April 2020 @ 2300
<sup>Updated By: Matt Stanley</sup>

# Deadlock Recovery Methods
There are four approaches to take when recovering from deadlock:
1. Inform the system operator, and allow them to take manual action.
2. Terminate one, more, or even all deadlocked processes.
3. Preempt resources
4. Back up processes and restart

# Process Termination
There are two basic approaches used in process termination.
1. Terminate all processes: This will definitely fix the deadlock, but at the expense of terminating more processes than 
necessary. This action is one of, if not the most common, solution adopted in operating systems. 
2. Terminate processes one at a time until the deadlock has been fixed. 
When terminating processes with this method, there are many factors that go into the order in which processes
should be terminated. This may include but is not limited to the following:
* Process Priorities
* How long the process has been running, and how close it is to completion.
* How many and what type of resources the process is holding. How easy they are to preempt and restore.
* How many more resources does the process need to complete?
* How many processes will need to be terminated?
* Whether the process is interactive or batch.
* Whether or not the process has made non-restorable changes to any resource.

# Preempting Resources
Preemption involves temporarily changing the process currently running on the CPU. The process being preempted is put on hold  with the intention of returning to it later, and its resources are given to other processes until the deadlock is fixed.

Just like with terminating processes, certain issues should be considered in preemption:
1. Which process to preempt - you want to take resources from the process that will involve the lowest costs. These costs typically follow the same criteria as determining which processes should be terminated.
2. Rollback – Before preempting a process, we ideally want to roll the process back to a safe state where the resource hasn’t been taken up by the process. Unfortunately, it is extremely difficult to determine a safe state from the current state. Most of the time, the solution is to do a total rollback, and start the process from the very beginning.
3. Starvation – Starvation occurs when the same process is chosen repeatedly to be preempted. This results in the process never being able to finish. In order to prevent this, many operating systems will limit the number of times a specific process may be preempted.

# Back up and Restart
With this method, all deadlocked processes are rolled back to some previously defined checkpoint and then restarted. This method requires that rollback and restart mechanisms be built into the operating system. One difficulty with this method is that the original deadlock may reoccur.


## Sources
[cs.uic.edu](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/7_Deadlocks.html)

[Everything2.com](https://everything2.com/title/resource+preemption)

Operating Systems Internals and Design Principles - 7th Edition, Author: William Stallings