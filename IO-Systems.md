## IO Systems
#### Updated: 30 Mar 2020 @ 1343
<sup>Updated By: Corbin Matamoros</sup>

### Definition: 

The operating system management of all input and output devices, such as monitors, mice, disk drives, speakers, and USB devices. No IO can be performed in user mode; all must be done in kernel mode through system calls.

**Figure 1 - The Steps to take for a blocking read request**

<img src="https://cs2.msutexas.edu/~opsysuser/images/blockingReadRequest.jpg" width="600" alt="The Steps to take for a blocking read request">

### Description:

A device - storage, communications, user-interface, or other - connects to the computer via buses and ports. Now, there are two ways the device can communicate with the computer: registers and memory mapping. Registers are linked to ports and have one of four characteristics: data-in (from the device to the host), data-out (from the host to the device), status (device state read by the host), and control (issuing commands to device from the host). Memory mapping is a preferred solution for devices that transition big chunks of data. In this mode, the processor assigns some of its address space for use by the device, to which the device will read and write. 


**Figure 2 - Typical IO Bus Structures**

<img src="https://cs2.msutexas.edu/~opsysuser/images/IO.jpg" width="600" alt="Figure 2 - Typical IO Bus Structures">

The OS has two IO management methods that allow the CPU to handle multiple events from different devices: Polling and Interrupt. If polling, the CPU constantly asks if the IO device needs its attention. More specifically, the device will wait until the CPU is not busy to signal it needs attention, at which point it sets a flag and writes its command to the data-out register. The CPU sees the flag, grabs the register contents, and executes them. After which, the CPU clears the device's command bit and repeats this process with other devices. If interrupt, the CPU uses the computer hardware to sense interrupts from devices after every instruction it executes. Once detected, the CPU halts the task it's executing and hands control to the interrupt handler, who then addresses the device issuing said interrupt. Afterwards, the handler returns control to the CPU. Should multiple interrupts be issued at once, the interrupt handler will prioritize them and stick them in a queue for service.

**Figure 3 - Interrupt-driven IO**

<img src="https://cs2.msutexas.edu/~opsysuser/images/interrupts.jpg" width="600" alt="Figure 3 - Interrupt-driven IO">

Direct-memory access (DMA) is a hardware-driven mechanism which allows devices direct access to a computer's memory (read and write) without using the CPU to transfer the data. The CPU will initiate the transfer, with the DMA controller signaling to the CPU when data transfer has completed. A simple example: a piece of software requests some data. The device driver allocates a DMA buffer and sends a signal to the device to write the data to it. Once the device has completed the transfer, it raises an interrupt and the interrupt handler gets the data and notifies the software the data has arrived. The software then resumes. 

**Figure 4 - A DMA transfer**

<img src="https://cs2.msutexas.edu/~opsysuser/images/DMA.jpg" width="600" alt="Figure 4 - A DMA transfer">

Devices can be categorized as either block, character, memory mapped file access, or network sockets (with a few special devices, like time-of-day clock or system timer). Block and character IO allow data to be accessed one block and one byte at a time, respectively. Memory-mapped file IO maps data to a set of memory addresses and uses the paging system in virtual memory to access it. Network devices transfer data most commonly through sockets, where data is sequentially written in and read out of both ends of a pipeline between two networked entities. The term for a bi-directional pipeline is "full-duplex."

Blocking vs non-blocking IO: if a process issues a blocking IO request, the process must wait for the request to return before continuing its operations. The IO request is blocking the process from executing. However, a non-blocking request immediately returns, with the process continuing its operations, whether or not the requested IO has returned in completion or in part. The IO request does not block the process for operating. If one would prefer the IO request return in completion, asynchronous IO allows the process to continue operations but still listen for the IO request to finish and return.

**Figure 5 - Synchronous (a) vs Asynchronous (b) methods**

<img src="https://cs2.msutexas.edu/~opsysuser/images/interrupts.jpg" width="600" alt="Figure 5 - Synchronous (a) vs Asynchronous (b) methods">

It is good practice to implement IO request scheduling to handle multiple IO requests of different magnitudes and priorities. Buffering involves devices writing data to a buffer. This data can be stockpiled until it reaches a decent size, at which point it is sent to the receiver. Buffering is kind to devices that operate slower than the device receiving the buffered data. It also supports copy semantics, since after data has been copied to the buffer, the application can change its version of the data and still maintain the original in the buffer for copying later. If an application wants faster access to data, the data can be cached. This is similar to buffering, but a caches holds a duplicate copy of data held elsewhere, whereas a buffer may hold the only version of a set of data. Spooling can be used for devices that do not support interleaved data streams (can't receive data from multiple sources). A SPOOL (Simultaneous Peripheral Operations On-Line) acts as a queue for data files. For example, a printer (which uses a SPOOL) has the print-scheduler send files one-by-one to the appropriate printer, since printer cannot received requests from multiple computers simultaneously.  

NOTE: IO requests can return an error bit should a transient or permanent error occur. 

### Sources:
1. [UIC (all images from here, too)](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/13_IOSystems.html)
2. [Tech Differences](https://techdifferences.com/difference-between-interrupt-and-polling-in-os.html)
3. [gauss.ececs.us.edu](http://gauss.ececs.uc.edu/Courses/c4029/lectures/dma.pdf)
4. [Rukshani Athapathu on Medium](https://medium.com/coderscorner/tale-of-client-server-and-socket-a6ef54a74763)