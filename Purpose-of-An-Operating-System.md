
#### Updated: 3 April 2020 @ 1841
<sup>Updated By: Ben Diekhoff</sup>

# Purpose of An Operating System
An operating system is software that that manages a computer's hardware and software. It serves as an interface between the computer and the user and is essential for performing any task on a computer.

![](https://cs2.msutexas.edu/~opsysuser/images/PurposeOfOS_01.jpg)

## Processor Management
![](https://cs2.msutexas.edu/~opsysuser/images/PurposeOfOS_Process.jpg)  
The OS is charge of [process mangement](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Processes-Management). That is, it controls which process can use the CPU, when it can access, and for how long. If a CPU has multiple cores, the OS will allocate processes between cores with [threading](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Threads).

## Memory Management
Any application or information being used on a computer needs to be in memory, or RAM. The Operating System is responsible for [managing memory](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Memory-Management). The OS keeps track of which parts of memory are being used and which parts are not being used. The OS also allocates and de-allocates memory when processes request it.  
Most operating systems use [virtual memory](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Virtual-Memory). Virtual memory allows each process to have its own address space, which allows for more efficient and secure usage of memory. It also allows for processes to run even when there is not enough physical memory available.
![](https://cs2.msutexas.edu/~opsysuser/images/PurposeOfOS_virtualMem.jpg)  


## Storage Management
![](https://cs2.msutexas.edu/~opsysuser/images/PurposeOfOS_File.gif)  
Like the processor or memory, the OS is also responsible for [storing and accessing data](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Storage-Management) on the computer's physical storage. The OS can create, modify, and delete files, and place them to specific locations on disk. File storage is abstracted for the sake of the user They can place files in specific directories, and names them. The OS also determines how files are accessed based on the file type. On disk, all data is collections of bits. The OS determines specifies whether a particular set of bits is a photo, music file, etc.

## IO systems Management
![](https://cs2.msutexas.edu/~opsysuser/images/PurposeOfOS_IO.png)    
The OS manages devices, such as keyboards, mice, webcams, and any other [input/output systems](https://github.com/rugbyprof/5143-Operating-Systems/wiki/IO-Systems). It allows for processes to request information from a device, which prompts the OS to communicate with the device through a driver and return the data to the process.



