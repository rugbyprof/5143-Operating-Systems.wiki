## Thrashing
#### Updated: 8th April 2020 @ 0018
<sup>Updated By: Jeremy Glebe</sup>
Thrashing is a very important topic in Operating Systems, but ultimately a simple one. If one is familiar with the concepts of **virtual memory**, **page faults** and **swapping**, then thrashing can be simplified as conditions in which an Operating System must perform a very large amount of swapping in a very short amount of time. Therefore, to explain thrashing in precise fashion, we will first go over the above terminology.

Virtual memory refers to the practice of create memory maps which include much more main memory than is actually available, allowing programs to load themselves into "main memory" as needed. In reality, however, when main memory is exceeded, the Operating System places programs into secondary memory and handles how they are loaded when needed.

Page faults refer to when a program is trying to access a part of memory which is mapped virtually, but does not actually exist. This means that the memory the program is trying to access is actually somewhere in secondary memory and must be retrieved by the operating system.

Most systems have a designated "swap space" where they store memory waiting to be loaded into main memory, and where they move things no longer in use. Swapping, as you might have guessed, is the act of taking memory currently located in main memory and swapping it with memory waiting in the swap space.

Now, with these concepts explained, we'll address again the concept of thrashing. Thrashing is the label given to an operating system having to perform a very large number of swaps. This usually happens with very large, very memory intensive programs. Since I/O is very very slow, and each swap requires I/O to move the existing stuff in main memory AND I/O to move the stuff in secondary memory, thrashing can create very serious performance impacts. Thus, several methods have been developed to handle thrashing situations.

This page is still a WIP. More to come soon.