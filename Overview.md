## Overview
#### Updated: 05 March 2020 @ 1900
<sup>Updated By: Ladelle Augustine</sup>

# Overview of CPU Scheduling 
## Scheduling Criteria.
### When thinking of what would be the best scheduling algorithm consider the following.
* **CPU utilization**:
    * It would be ideal for the CPU to be busy 100% of the time and waste 0 CPU cycles.
    * On a real system CPU usage should range from 40% to 90%.
* **Throughput**:
    * The number of processes completed per unit time. 
    * Range from 10 seconds to 1 hour depending on the certain processes.
* **Turnaround time**:
    * The time required for a certain process to complete from submission time to completion.
    * Wall Clock time.
* **Waiting time**:
    * The time processes spend in the ready queue waiting to get on the CPU.
* **Response time**:
    * The time it takes in an interactive program from the issuance of a command to the beginning of the response to that command.

# Overview Of A Few Scheduling Algorithms
### Some Common scheduling strategies.

<img src="https://cs2.msutexas.edu/~opsysuser/images/FCFS.png" >

1. **FCFS " First Come First Serve" Scheduling**:
     * This is a FIFO queue
     * Simple but can have some very long average wait times especially, if the first process that gets there takes a longer time.

<img src="https://cs2.msutexas.edu/~opsysuser/images/SJF1.png" >

2. **SJF " Shortest Job First" Scheduling**:
     * Pick the fastest & smallest job that needs to be done, get it out of the way first then, repeat again by picking the fastest and smallest job.
     * This algorithm picks a process based on the next shortest CPU burst.

<img src="https://cs2.msutexas.edu/~opsysuser/images/priority scheduling.png" >

3. **Priority Scheduling**:
     * This is more of a general case of SJF, in which each job is assigned a priority and the job with the highest priority gets scheduled first.

<img src="https://cs2.msutexas.edu/~opsysuser/images/Round-Robin-Scheduling.png" >

4. **Round Robin Scheduling**: 
    * This is similar to FCFS scheduling, except that the CPU bursts are assigned with limits called time quantum. 
    * When the process is given the CPU, a timer is set for whatever value has been set for a time quantum.


# Sources:
1. [Study Tonight](https://www.studytonight.com/operating-system/cpu-scheduling)
2. [Geeks for Geeks](https://www.geeksforgeeks.org/cpu-scheduling-in-operating-systems/)