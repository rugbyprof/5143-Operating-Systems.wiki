## Process Control Block
#### Updated: 30 April 2020 @ 16160
<sup>Updated By: Jeremy Glebe</sup>

### A process control block is a data structure of operating system, using for saving the information of process. That usually includes:

### Process control

Process control is the general term applied to concepts involving the PCB and process management. The below subjects are branches of process control and are explained in depth.

### Process state: new, ready, running, waiting and block

**new** or **created** describes a process which has been stored but has not yet been scheduled for usage of any of the system's resources. Most of the time, the scheduler automatically approves processes. Large distributed systems may not approve automatically in order to avoid spreading their resources too thin.

**ready** describes a process which is schedules and waiting its turn to utilize the system's resources.

**running** describes a process which is actively running inside the CPU and utilizing system resources.

**blocked** describes a process which cannot run until a condition is met, such as receiving input from the user. This is not the same as waiting for its turn in the process schedule, as it is relying on outside factors.

**waiting** is a key word with different meanings. Depending on the diagram/reference, waiting may be used in place of the *ready* state or the *blocked* state.

![Process States diagram](https://i.stack.imgur.com/KqZRe.png)
*a diagram of process states in action*

### Process identification

In every operating system, some form of unique process identifier is assigned to every new process. The PID is usually the first piece of information stored in a control block so that other processes can ensure they've accessed the correct process. (Other processes may need a process's pid, such as the cases of process managers or subprocesses) What form the identifiers take and where they are stored is somewhat arbitrary, with no significant effects on performance despite the differences between platforms.

![process table with pid->pcb mapping](https://media.geeksforgeeks.org/wp-content/uploads/process-control-block.jpg)
*process table with pid->pcb mapping*

