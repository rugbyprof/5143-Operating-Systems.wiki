## CPU Scheduling
#### Updated: 05 March 2020 @ 1900
<sup>Updated By: Ladelle Augustine</sup>

# What Is CPU Scheduling?

* **CPU Scheduling** is a process that allows one process to use the CPU while the execution of another process is on **HOLD**(in waiting state) because of the unavailability of any resource like I/O etc. In doing this the operating system makes the computer more **productive**.

* When the CPU becomes idle, the operating system MUST select one of the processes in the ready queue to be executed. The selection process is carried out by the **short-term scheduler** also known as CPU scheduler. 
* The scheduler selects from among the processes in the memory that are ready to be executed and designates the CPU to one of them.

<img src="https://cs2.msutexas.edu/~opsysuser/images/cpuprocess.png" >

# Dispatcher
* The dispatcher is the module that gives control of the CPU to the process selected by the short-term scheduler. 
* This involves switching context, switching to user mode, jumping to the proper location in the user program to restart that program from where it left last time. The dispatcher is expected to be as fast a possible because it is called during every process switch. 

# Types Of Scheduling.
   1. **Long-term scheduling**:
        * Decides which processes are going to run on the system.
   2. **Medium-term scheduling**
        * Decides how many processes are going to be running on the CPU actively right now.
   3. **Short-term scheduling**
        * Executes tasks as efficiently as possible.
   4. **I/O scheduling**

<img src="https://cs2.msutexas.edu/~opsysuser/images/typesofscheduling.png" >

# CPU Scheduling Circumstances:
   1. A process switches from the **RUNNING** state to the **WAITING **state.
        * Example: For I/O request or invocation of wait for the termination of one the child processes.
   2. A process switches from the **RUNNING** state to the **READY** state.
        * Example: When an interrupt occurs.
   3. A process switches from the **WAITING** state to the **READY** state.
        * Example: Completion of I/O
   4. A process terminates.

* Circumstance 1 and 4 shows there is no choice in terms of scheduling. 
  * A **NEW** process if it exists in the ready queue **MUST** be selected for execution.
* Circumstance 2 and 3 shows there is a choice.
* For Circumstance 1 & 4 the scheduling scheme is non-preemptive.
* For Circumstances 2 & 3 the scheduling scheme is preemptive.

# Non-Preemptive Scheduling
* When non-preemptive scheduling occurs, once the CPU has been assigned to a process, the process keeps the CPU **UNTIL** it releases the CPU, by **terminating** or **switching** to the **waiting** state.
* This scheduling is used by **Microsoft Windows & Apple Macintosh** operating system. 
* Because it does not require the special hardware(**ex. a timer**) non-preemptive scheduling is the only method that can be used on certain hardware platforms.

# Preemptive Scheduling
* When preemptive scheduling occurs, the tasks are usually assigned with priorities. 
* Sometimes it is necessary to run a certain task that has a higher priority before another task although it is running. Because of this the running task is interrupted for some "time" and resumes later when the priority task has finished its execution.

# Switch over the OVERVIEW to get more information.
* [Background of Virtual Memory](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Overview)

# Term to know 
  * **CPU** = Central Processing Unit.
  * **Dispatcher Latency**: is the time it takes for the dispatcher to stop one process and start another process.
# Sources:
1. [Study Tonight](https://www.studytonight.com/operating-system/cpu-scheduling)
2. [Geeks for Geeks](https://www.geeksforgeeks.org/cpu-scheduling-in-operating-systems/)
