## Multitasking, and Multicore and Multiprocessor Organization
#### Updated: 31 Mar 2020 @ 1429
<sup>Updated By: Corbin Matamoros</sup>

### Multitasking
In the earlier days of computers, processors spent too much time idle, often waiting on the much slower IO devices. Operating systems ran jobs in simple sequence, with JOB1 going first, JOB2 going second, etc. If performed with a multitasking / multiprogramming OS, each job can run in parallel. Now, with interrupt-driven IO or direct memory access, the processor can issue a command to IO and switch to another job while it's waiting for the IO to finish the command. The techniques called 'time sharing' and 'time slicing' also derive from multitasking. In the former, the OS divides processor time among all user programs simultaneously accessing the system. In the latter, the OS assigns each user program an amount of time to execute, and at the end of their time, it switches to another program to run for that same time. 

**Figure 1 - Multiprogramming Example**

<img src="https://cs2.msutexas.edu/~opsysuser/images/multitasking.png" width="400" atl="Figure 1 - Multiprogramming Example">

### Multiprocessor and Multicore Organization
As opposed to a uniprocessor environment, a symmetric multiprocessor environment includes two or more linked processors that are comparable in capability, share the same resources, perform the same functions, and are controlled by an operating system that provides communication between processors at even the data element level. These processors can work in parallel and even act as each other's backup should one fail. Of course, this architecture comes with its own complications, such as cache coherence (data modified in one processor's cache could invalidate the data in another processor's cache). 

**Figure 2 - Symmetric Multiprocessor Organization**

<img src="https://cs2.msutexas.edu/~opsysuser/images/mutliprocessorOrg.png" width="400" atl="Figure 2 - Symmetric Multiprocessor Organization">

When multiple processors can be placed on one chip (read: multiple cores can be placed on one die) the processor become multi-core. A processor with multiple cores is, no duh, a multicore processor, where each core possesses the same hardware found in a single-core processor: an ALU, a control unit, caches, pipeline hardware, etc. 

**Figure 3 - Intel Core i7 Block Diagram**

<img src="https://cs2.msutexas.edu/~opsysuser/images/intel.png" width="400" atl="Figure 3 - Intel Core i7 Block Diagram">

### Sources
1. [Operating Systems: Internals and Design Principles by William Stallings, 7th edition (Figures 2 and 3 from here)](https://www.pearson.com/us/higher-education/product/Stallings-Operating-Systems-Internals-and-Design-Principles-7th-Edition/9780132309981.html)
2. [Computer Organization and Architecture: Designing for Performance by William Stallings, 8th edition (Figure 1 from here)](https://www.pearson.com/us/higher-education/product/Stallings-Computer-Organization-and-Architecture-Designing-for-Performance-8th-Edition/9780136073734.html)