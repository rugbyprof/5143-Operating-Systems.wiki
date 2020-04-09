## Thrashing
#### Updated: 8th April 2020 @ 0018
<sup>Updated By: Jeremy Glebe</sup>
Thrashing is a very important topic in Operating Systems, but ultimately a simple one. If one is familiar with the concepts of **virtual memory**, **page faults** and **swapping**, then thrashing can be simplified as conditions in which an Operating System must perform a very large amount of swapping in a very short amount of time. Therefore, to explain thrashing in precise fashion, we will first go over the above terminology.

Virtual memory refers to the practice of create memory maps which include much more main memory than is actually available, allowing programs to load themselves into "main memory" as needed. In reality, however, when main memory is exceeded, the Operating System places programs into secondary memory and handles how they are loaded when needed.

Page faults refer to when a program is trying to access a part of memory which is mapped virtually, but does not actually exist. This means that the memory the program is trying to access is actually somewhere in secondary memory and must be retrieved by the operating system.

Most systems have a designated "swap space" where they store memory waiting to be loaded into main memory, and where they move things no longer in use. Swapping, as you might have guessed, is the act of taking memory currently located in main memory and swapping it with memory waiting in the swap space.

Now, with these concepts explained, we'll address again the concept of thrashing. Thrashing is the label given to an operating system having to perform a very large number of swaps. This usually happens with very large, very memory intensive programs.

Another place this happens quite frequently in multi-programming. While multi-programming is generally associated with performance increases, due to the use of multiple cores or the distribution of repetitive tasks to reduce workload, thrashing has become one of its greatest weaknesses. Every time the CPU chooses to address a different process's needs, there is a context switch which requires numerous swaps in memory. Since main memory only contains data relevant to process 1, all of process 2's necessary data must be swapped in. Over time, multi-programming quits increasing performance as the impact of thrashing becomes too much.

![thrashing relative to multi-programming](https://media.geeksforgeeks.org/wp-content/uploads/2-103.png)
*thrashing relative to multi-programming*

Since I/O is very very slow, and each swap requires I/O to move the existing stuff in main memory AND I/O to move the stuff in secondary memory, thrashing can create very serious performance impacts. Thus, several methods have been developed to handle thrashing situations.

This page is still a WIP. More to come soon.