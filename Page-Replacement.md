## Page Replacement
#### Updated: 06 Apr 2020 @ 1720
<sup>Updated By: sai chand kilari</sup>

Since actual physical memory is much smaller than virtual memory, page faults happen. In case of page fault, Operating System might have to replace one of the existing pages with the newly needed page. Different page replacement algorithms suggest different ways to decide which page to replace. The target for all algorithms is to reduce the number of page faults. In an operating system that uses paging for memory management, a page replacement algorithm is needed to decide which page needs to be replaced when new page comes in.

## Different page replacement algorithms:

## First In First Out (FIFO) algorithm

1)Oldest page in main memory is the one which will be selected for replacement.

2)Easy to implement, keep a list, replace pages from the tail and add new pages at the head.


## Optimal Page algorithm

1)An optimal page-replacement algorithm has the lowest page-fault rate of all algorithms.
 An optimal page-replacement algorithm exists, and has been called OPT or MIN.

2)Replace the page that will not be used for the longest period of time. Use the time when
 a page is to be used.


## Least Recently Used (LRU) algorithm

1)Page which has not been used for the longest time in main memory is the one which will be
 selected for replacement.

2)Easy to implement, keep a list, replace pages by looking back into time.


## Page Buffering algorithm

1)To get a process start quickly, keep a pool of free frames.

2)On page fault, select a page to be replaced.

3)Write the new page in the frame of free pool, mark the page table and restart the process.

4)Now write the dirty page out of disk and place the frame holding replaced page in free pool.


## Least frequently Used(LFU) algorithm

1)The page with the smallest count is the one which will be selected for replacement.

2)This algorithm suffers from the situation in which a page is used heavily during the initial 
phase of a process, but then is never used again.


## Most frequently Used(MFU) algorithm

1)This algorithm is based on the argument that the page with the smallest count was probably
 just brought in and has yet to be used.