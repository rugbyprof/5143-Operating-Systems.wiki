## Process Control Block
#### Updated: 9 April 2020 @ 15:40
<sup>Updated By: Jeremy Glebe</sup>

### A process control block is a data structure of operating system, using for saving the information of process. That usually includes:

### Process state: new, ready, running, waiting and block

**new** or **created** describes a process which has been stored but has not yet been scheduled for usage of any of the system's resources. Most of the time, the scheduler automatically approves processes. Large distributed systems may not approve automatically in order to avoid spreading their resources too thin.

**ready** describes a process which is schedules and waiting its turn to utilize the system's resources.

**running** describes a process which is actively running inside the CPU and utilizing system resources.

**blocked** describes a process which cannot run until a condition is met, such as receiving input from the user. This is not the same as waiting for its turn in the process schedule, as it is relying on outside factors.

**waiting** is a key word with different meanings. Depending on the diagram/reference, waiting may be used in place of the *ready* state or the *blocked* state.

![Process States diagram](https://i.stack.imgur.com/KqZRe.png)
*a diagram of process states in action*

### Process identification

### Process control

This page is still a WIP. More to come soon.
