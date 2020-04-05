
#### Updated: 4 April 2020 @ 0202
<sup>Updated By: Ben Diekhoff</sup>

## Page Table
A page is a data structure that the virtual memory system of OS uses to store the mapping between virtual and physical addresses. Processes in the CPU use virtual addresses, but main memory only uses physical addresses. Page tables are necessary because of non-contiguous memory allocation and virtual memory.

## Purpose of the page table
Processes use virtual memory because it allows them to assume they're working with one large chunk of contiguous memory. Two different processes can use memory location 1024 and each location will contain different information. In reality, the processes are using information from two separate physical locations in memory. When a process requests information from location 1024, the operating system needs a way to find it in physical memory. To do this, it uses the page table.

## How page tables work
<img src="https://cs2.msutexas.edu/~opsysuser/images/PageTable_translation.jpg" width="400">   

Page tables don't map individual virtual addresses to individual physical addresses. Instead, they map pages. A page is a range of memory addresses. Ranges are used instead of individual addresses to avoid overly large page files. 
If process A requests information from memory, the CPU's memory management unit checks a cache of recent mapped addresses called the translation lookaside buffer. If the mapping is found, there is no need to use the page table. If the mapping is not found, the page table is checked and the physical location is returned.
It's possible for a page table lookup to fail. One reason is due to programmer error, for example, trying to access an an index outside of an array's bounds. Another reason is the page has been [paged](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Paging) to storage. 

## Example
Process A virtual locations 0 - 1023 map to physical locations 2048 - 3071. For process B, virtual locations 0 - 1023 map to physical locations 1024 - 2047. In reality, a page hold a larger range of addresses, but the logic is the same. Process A and B both request memory location 10. In this case, 10 is the offset, which is how the specific location is found from the range of addresses. The page table will point A and B to location 2048+10 and 1024+10, or 2058 and 1034.

## Data in a page table
<img src="https://cs2.msutexas.edu/~opsysuser/images/Mem_pageTable.jpg" width = 400>


At their most basic, a page table entry only holds the mapping between virtual and physical address. However, on most modern systems, an entry in the page table contains more information, as seen in the image below:  
### 
<img src="https://cs2.msutexas.edu/~opsysuser/images/PageTable_entry3.png" >

Additionally, page table entries can be associated with a process ID, so two processes running at the same time will not be able to share an address space.




