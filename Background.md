## Background
#### Updated: 05 March 2020 @ 1900
<sup>Updated By: Ladelle Augustine</sup>

# Virtual Memory Background
<img src="https://cs2.msutexas.edu/~opsysuser/images/pic8earlycom.png" >

In early computers, **ALL** programs running on a computer shared a single physical address space. This resulted in many limitations.

1. running multiple programs, programs have to fit in whatever spot is unoccupied at that moment, leading to memory quickly cutting into inconvenient spans. 
2. Programs could interfere with each other causing unstable and insecure systems.
3. The memory that actually exists on a given machine would not be enough for programs that required more memory.

During the 1960s and early 70s, the technique called Virtual memory was developed that solved those problems.

# Lets think if virtual memory didn't exist?
Most computers today have 32 or 64 megabytes of RAM available for the CPU to use. This amount of RAM is not enough to run all of the programs that most users expect to run at once. 

### Example:
<img src="https://cs2.msutexas.edu/~opsysuser/images/pic4multipleappopen.png" >

   * If you load an e-mail application, a web browser, word, and a music app into RAM at the same time, we can say that 32 Megabytes is not enough to hold it all.
     * If there was no virtual memory, then once you fill up all the "Random Access Memory" also known as RAM your computer would say, **"Can Not Load Any More Application, Close Another Application To Load A New One."**
     * With virtual memory, the computer can look at RAM for areas that have not been recently used and copy the new application. This happens automatically. However, the read & write speed of a hard drive is slower than RAM. The technology of a hard drive is not really focused on accessing smaller pieces of data at a time. 
     * If the operating system relies heavily on virtual Memory there will be a noticeable performance decline. Changing from one task to another is when you would feel the slowness.
     * When an operating system has to constantly swap information back and forth between RAM & hard disk. This is called Thrashing. Thrashing makes the computer feel very very slow. To prevent thrashing it is usually necessary to reduce the number of applications being run simultaneously or increase the amount of RAM in the system.

# What The Computer Operating System Uses:
<img src="https://cs2.msutexas.edu/~opsysuser/images/picture2VM.png" >

   * A combination of hardware & software, mapping memory addresses used by the program (virtual memory) into physical addresses in the computer memory. 
   * Main storage, as seen by a process or task, appears as a contiguous address space or collection fo contiguous segments.
   * Operating system manages virtual address spaces and the assignment of real memory to virtual memory. Address translation hardware in the CPU also known as **"Memory Management Unit"** (MMU) automatically translates virtual addresses to physical addresses.

# Benefits of Virtual Memory 
1. Freeing applications from having to manage a shared memory space.
2. Increases security due to memory isolation.
3. Using more memory than might be physically available by using the technique of paging.

# Sources:
1. [Enterprise Storage ](https://www.enterprisestorageforum.com/storage-hardware/virtual-memory.html)
2. [Geeks for Geeks](https://www.geeksforgeeks.org/virtual-memory-in-operating-system/)
3. [Techtarget](https://searchstorage.techtarget.com/definition/virtual-memory)
