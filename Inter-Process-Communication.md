
#### Updated: 5 April 2020 @ 0215
<sup>Updated By: Ben Diekhoff</sup>

## Inter Process Communication
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_01.png" width="400"> 
  
Inter process communication (IPC) is a set of methods that processes use to communicate and coordinate with each other. IPC helps facilitate multiple processes running [concurrently](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Principles-of-Concurrency) on an operating system, and allows for a program to handle multiple user requests at the same time.
Common methods of inter process communication are:
* Pipes
* Message Passing
* Shared Memory


## Pipes
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_pipes.png" width="400"> 

Pipes are mostly used for communication between related processes. There are two kinds of pipe, anonymous and named. Anonymous pipes are user for IPC on a local machine. They're directional, so to have back and forth communication between two processes, two pipes are required. Named pipes are usually files that processes can read to and write from. They can be used on to communicate between two processes on remote machines. Unlike anonymous servers, they can be either directional or two way.   

## Message Passing
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_pass.png" width="400"> 

Message passing allows processes to write and read messages to and from a message queue, which is a lined list stored in the kernel. This can be done synchronously, where the sending process waits until the receiving process has finished receiving (Like a phone call), or asynchronously, where the receiving process can receive the message at a later time (like an email).


## Shared Memory
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_sharedMem.png" width="700"> 

Shared memory is the fastest method of IPC, because it's a single section of memory that's constantly being updated. There's no need to send and receive files. However, with multiple processes modifying the same set of information, there's the possibility of race conditions. Therefore, the processes need to be [synchronized](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Process-Synchronization).