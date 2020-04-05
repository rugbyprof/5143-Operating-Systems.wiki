
#### Updated: 4/4 Apr 2020 @ 2219
<sup>Updated By: Ben Diekhoff</sup>

## Inter Process Communication
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_01.png" width="400"> 
  
Inter process communication (IPC) is a set of methods that processes use to communicate and coordinate with each other. IPC helps facilitate multiple processes running [concurrently](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Principles-of-Concurrency) on an operating system, and allows for a program to handle multiple user requests at the same time.
Common methods of inter process communication are:
* Pipes
* Message Passing
* Shared Memory
* Semaphores

## Pipes
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_pipes.png" width="400"> 

Pipes are mostly used for communication between related processes. There are two kinds of pipe, anonymous and named. Anonymous pipes are user for IPC on a local machine. They're directional, so to have back and forth communication between two processes, two pipes are required. Named pipes are usually files that processes can read to and write from. They can be used on to communicate between two processes on remote machines. Unlike anonymous servers, they can be either directional or two way.   

## Message Passing
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_pass.png" width="400"> 
Message passing allows processes to write and read messages to and from the queue. This can be done synchronously, where the sending process waits until the receiving process has finished receiving (Like a phone call), or asynchronously, where the receiving process can receive the message at a later time (like an email). 


## Shared Memory
<img src="https://cs2.msutexas.edu/~opsysuser/images/IPC_share# .png" width="400"> 


## Semaphores