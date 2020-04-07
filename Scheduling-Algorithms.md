## 
#### Updated: 6 April 2020 @ 2224
<sup>Updated By: Demi Fasanya</sup>

# Scheduling Algorithms

Processes are assigned to the CPU based on particular scheduling algorithms. There are **SIX** popular process scheduling algorithms.
* First-Come, First-Served (FCFS) Scheduling
* Shortest-Job-Next (SJN) Scheduling
* Priority Scheduling
* Shortest Remaining Time
* Round Robin(RR) Scheduling
* Multiple-Level Queues Scheduling

These algorithms are either **non-preemptive** or **preemptive**. 

Non-preemptive scheduling will not interrupt a process until it completes execution/allotted time.
Preemptive scheduling will interrupt a process if necessary, due to the algorithm being used.


## First Come First Serve (FCFS)

* Jobs are executed on first come, first serve basis, can also be called FIFO (First In First Out), just like a queue.
* It is typically a non-preemptive scheduling algorithm. This is because the process that is at the head of the queue will be allowed to run to completion before the next process gets CPU time.
* It can be poor in performance as the average wait time can be high depending on the burst times of each process and the order in which execution will take place.

![FCFS](https://cs2.msutexas.edu/~opsysuser/images/fcfs_fifo.jpg)

_As in the image above, processes are given CPU time in the order in which they arrived_


The average wait times for the FCFS scheduling algorithm can be calculated. Please see - [FCFS Average Wait Times](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Overview)


## Shortest Job Next (SJN)
* This is also known as shortest job first, or SJF. Shortest job will always be executed first.
* This can be a non-preemptive and also a pre-emptive scheduling algorithm. If a job which has a shorter execution time comes into the ready queue, the job being executed will be stopped to allow the shorter job run.
* Best approach to minimize waiting time.
* Easy to implement in Batch systems where required CPU time is known in advance.
* Impossible to implement in interactive systems where required CPU time is not known.
* The processor should know in advance how much time the process will take.


The average wait times for the SJF scheduling algorithm can be calculated. Please see - [SJF Average Wait Times](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Overview)


## Priority Scheduling
* Priority scheduling is a non-preemptive algorithm and one of the most common scheduling algorithms in batch systems.
* Each process is assigned a priority. The process with highest priority is to be executed first and so on.
* Processes with same priority are executed on first come first served (FCFS) basis.
* Priority can be decided based on memory requirements, time requirements or any other resource requirement.


The average wait times for the Priority scheduling algorithm can be calculated. Please see - [Priority Average Wait Times](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Overview)


## Shortest Remaining Time
* Shortest remaining time (SRT) is the preemptive version of the SJN algorithm.
* The processor is allocated to the job closest to completion but it can be preempted by a newer ready job with shorter time to completion.
* Impossible to implement in interactive systems where required CPU time is not known.
* It is often used in batch environments where short jobs need to give preference.

## Round Robin Scheduling
* Round Robin is a preemptive process scheduling algorithm.
* Each process is provided a fix time to execute, it is called a time quantum.
* Once a process is executed for a given time period, it is preempted and another process executes for a given time period as well, continuously in that fashion.
* Context switching is used to save states of preempted processes.
* Can be visualized as a wheel of processes

![Round Robin](https://cs2.msutexas.edu/~opsysuser/images/rrobin.gif)

_The **time quantum** in the round robin scheduling above is 2 units_

### Average Wait Time - Round Robin
The average waiting time for a Round Robin Scheduling is shown below:

![Round Robin Average Wait Time](https://cs2.msutexas.edu/~opsysuser/images/rrobinaveragewaittime.jpeg)


## Multiple-Level Queues Scheduling
Multiple-level queues are not an independent scheduling algorithm. They make use of other existing algorithms to group and schedule jobs with common characteristics.

* Multiple queues are maintained for processes with common characteristics.
* Each queue can have its own scheduling algorithms.
* Priorities are assigned to each queue.

For example, CPU-bound jobs can be scheduled in one queue and all I/O-bound jobs in another queue. The Process Scheduler then alternately selects jobs from each queue and assigns them to the CPU based on the algorithm assigned to the queue.


# Sources
[OS Scheduling Algorithms - Tutorials Point](https://www.tutorialspoint.com/operating_system/os_process_scheduling_algorithms.htm)
