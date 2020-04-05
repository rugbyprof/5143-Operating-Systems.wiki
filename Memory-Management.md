#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: Whoever Authored Page</sup>
## Memory Management
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_intro.jpg" width = 400>

Memory Management is the methods of the OS in organizing and using memory in the most efficient way possible. Ideally, the OS can provide each process as much memory as it needs and keep memory free for new processes that request it. Below are some of the facets of memory management


## Swapping
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_swapping.jpg" width = 400>

[Memory swapping](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Swapping) is the process of moving an entire process from main memory into secondary storage (usually a hard drive), and moving data from the hard drive into main memory as needed. The OS swaps data into secondary storage when it runs out of physical memory, and swaps data from secondary storage back into main memory when the data is requested.

## Contiguous Memory Allocation
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_contig.jpg" width = 400>

[Contiguous memory allocation](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Contiguous-Memory-Allocation) is the simplest method for allocating memory. The physical memory is partitioned into two pieces. One piece is for the operating system, and the other piece is for non-OS processes. Processes are allocated to consecutive memory addresses in predefined blocks, as opposed to being split up and allocated to different, nonconsecutive addresses in memory.

## Paging 
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_paging.jpg" width = 400>

[Paging](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Paging) is similar to swapping, in that it involves swapping data to and from main memory and secondary storage. However, paging only moves pages between the two. So part of the process can exist in physical memory, and other parts can reside in secondary storage. Swapping moves a process' entire address space from main memory to secondary storage, or vice-versa. Paging is a benefit afforded to us by non-contiguous memory allocation.

## Page Table
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_pageTable.jpg" width = 400>

A [page table](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Page-Table) is a data structure that the virtual memory system of OS uses to store the mapping between virtual and physical addresses. Processes in the CPU use virtual addresses, but main memory only uses physical addresses. Page tables are necessary because of non-contiguous memory allocation and virtual memory. 

## Segmentation
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_segment.jpg" width = 400>

[Segmentation](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Segmentation) is similar to paging in the sense that both involve dividing memory up into blocks. However, while paging divides memory into fixed block sizes (usually 4KB), segmentation divides memory in to variable-sized blocks. 
