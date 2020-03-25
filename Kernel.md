## Kernel
#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: Corbin Matamoros</sup>

### Definition: 
The kernel is a memory-resident operating system program that serves as the mediator between applications and computer hardware, from delegating CPU time, memory, and other resources to managing system calls and communicating with IO devices.

### Description:
Although the difference between the operating system and the kernel can be difficult to understand, for the purposes of this wiki page, they will both mean the same, as their functionalities are very similar. 

When a computer boots up, the kernel is the first program that loads into memory, maintaining control over the system resources until the computer is shut down. In between boot up and shut down, the kernel will accept inputs from applications and users, and manage resources to provide support for the callers. A shell offers the means for users to communicate with the kernel, something most developers are very familiar with (for examples, Linux users execute command line instructions through a shell). For example, in the context of a shell, command line instructions are sent to the kernel to modify the read-write-execute permissions of a file (the modular representation of data in a computer). This interface between the application / user and the kernel is necessary to open, close, read, and write to files and perform other necessary system calls, so the operating system often comes with an API or library that allows access to the functions of the kernel. Every time a character prints to a monitor or the cursor moves to click a button, the kernel orchestrates it all.

The kernel is also in control of guarding against faults and malicious behaviour. How can this be done? Through:

1. **Capabilities**: Public objects offered to user code that provide limited access to the underlying private objects in the kernel. For example, the kernel can perform all file modification actions on any file, but if a user wants to access the file, the kernel can offer them only permissions to read the file, or read-write to the file, depending on the user's permissions. 

2. **Language-based protection**: As opposed to hardware-based protection, which stops user programs from accessing data they shouldn't at the hardware component level (say, the CPU stopping program execution when it notices a rule violation), language-based protection methods operate at the compiler level. If code was not compiled by an approved compiler, the kernel will refuse its execution. This puts the onus on the language developers, letting them design the compiler to discourage users from violating security requirements.

Additional kernel responsibilities include inter-process communication and I/O device management. For the former, the kernel could utilize semaphores or message passing, where message passing provides more flexibility ***FILL IN MORE HERE***. As for the latter, the kernel operates the devices through their own drivers. The use of drivers reduces the complexity of programming for them, and provides a more abstract method of control for the kernel. The kernel will receive requests for a device and call the corresponding device function through the driver and let the device do the rest. 

## Sources
1. [Wikipedia](https://en.wikipedia.org/wiki/Kernel_(operating_system))
2. [The Windows Club](https://www.thewindowsclub.com/what-is-a-kernel-in-os-what-are-the-types-of-kernel)
3. [Quora](https://www.quora.com/What-exactly-is-the-Kernel-How-does-it-differ-from-OS)
4. [webopedia](https://www.webopedia.com/TERM/K/kernel.html)