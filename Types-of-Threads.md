## 
#### Updated: 6 April 2020 @ 130
<sup>Updated By: Matt Stanley</sup>

# There are two main categories of threads: 
user-level threads (ULTs)

kernel-level threads(KLTs), also called system-level threads

## User – level threads:
In pure user-level threads, all of the work during thread management is done by the application itself, and the kernel is not aware of the existence of threads. Applications can be programmed to be multithreaded by using a threads library, which contains code for creating and destroying threads, scheduling thread execution, passing messages and data between threads, and saving and restoring thread contexts.

![](https://cs2.msutexas.edu/~opsysuser/images/user_thread.jpg)

### Advantages of user-level threads:
1. Thread switching does not require kernel mode privileges, since all of the thread management is within the user address space of a process. Therefore, the process will not switch to kernel mode in order to do thread management. This saves the overhead of switching between the two kernel modes.

2. Scheduling can be application specific. Some applications may benefit from different scheduling algorithms. With user-level threading, the scheduling algorithm can be tailored to best fit the application without disturbing the operating system’s scheduler.

3. User-level threading will run on any operating system. The threads library is a set of application-level functions that will be shared by all applications.

4. User-level threads are easier to create than kernel-level threads.

### Disadvantages of user-level threads:
1. In a typical operating system, many system calls are blocking. When a user-level thread executes a system call that blocks, not only is the executed thread blocked, but also all of the threads within the process will be blocked. One way around this problem is jacketing.

2. In pure user-level threading, a multithreaded application can’t take advantage of multiprocessing. A kernel will assign one process to only one processor at a time. This means that only a single thread within a process will be executed at a time. 


## Kernel-level threads:
In kernel-level threading, all of the work of thread management is done by the kernel and threads are handled by the operating system. There is no thread management code in the process itself, but simply an application programming interface (API) to the kernel thread facility. Windows is a prime example of kernel-level threading.

![](https://cs2.msutexas.edu/~opsysuser/images/kernal_thread.jpg)

### Advantages of kernel-level threading:
1. Each thread can be treated separately, rather than having one process sliced over many threads.

2. A thread blocking in the kernel will not stop all other threads in the same process.

### Disadvantages of kernel-level threading:
1. The transfer of control from one thread to another within the same process will require a mode switch to the kernel.

2. Kernel-level threads are more complicated to create and manage.
