## 
#### Updated: 6 April 2020 @ 2225
<sup>Updated By: Demi Fasanya</sup>

# **Process Scheduling** 

This involves the removal of one process from the CPU while another process takes its place to undergo execution.
Several processes can be loaded into memory, but only one will be be allowed to use the CPU at a time.
Processes are loaded into queues while they wait their turn to use the CPU.

## Process Scheduling Queues
* **Job Queue** - This queue keeps all the processes in the system.
* **Ready Queue** - This queue keeps a set of all processes residing in main memory, ready and waiting to execute. A new process is always put in this queue.
* **Device Queue** - The processes which are blocked due to unavailability of an I/O device constitute this queue.

![Process Scheduling](https://cs2.msutexas.edu/~opsysuser/images/processscheduling.jpg)

The OS can use different policies to manage each queue (FIFO, Round Robin, Priority, etc. These are discussed in depth under "Process Scheduling Algorithms"). The OS scheduler determines how to move processes between the ready and run queues which can only have one entry per processor core on the system; in the above diagram, it has been merged with the CPU.

### Processes exist in 2 states 
* **Running** - When a new process is created, it enters into the system as in the running state.
* **Not Running** - Processes that are not running are kept in queue, waiting for their turn to execute. Each entry in the queue is a pointer to a particular process. The queues are implemented using linked list. 

When a process is interrupted, that process is transferred in the waiting queue. If the process has completed or aborted, the process exits. In either case, **the dispatcher** is responsible to select a process from the queue to execute next.


# Source
[OS Process Scheduling - Tutorials Point](https://www.tutorialspoint.com/operating_system/os_process_scheduling.htm)

