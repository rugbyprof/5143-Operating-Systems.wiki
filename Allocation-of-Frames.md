## Allocation of Frames
#### Updated: 6 April 2020 @ 0120
<sup>Updated By: Matt Stanley</sup>

# Allocation of Frames
Allocation of frames is focused on determining on the best way of allocating a fixed amount of free memory among the current processes. 

The simplest case of allocating frames is a single-user system. When a user system starts execution, it will generate a sequence of page faults. Free frames from the free-frame list will be given to every page fault until the free-frame list has been exhausted. Once this happens, a page replacement algorithm will be used to select which page to replace with each new page until the process terminates. Once the process ends, the frames will be placed back into the free-frame list. 

# Frame Allocation Algorithms

## Equal Allocation 
One way to allocate frames is to split them equally among all processes. For example, if there are 5 processes and 63 frames, each process will receive 12 frames. The frames that are not being used can be used as a free-frame buffer pool. The main disadvantage of this technique is that various processes will need different amounts of memory. It is a waste of frames to give a small process that only needs a few frames more than necessary. A solution to this problem is proportional allocation.

## Proportional Allocation 
In proportional allocation, frames are split between processes in accordance to their size. For a process pi of size si, the number of allocated frames is:

> aframes = (si  / s ) * m
 
> S: sum of the size of all the processes

> m: the number of frames in the system

> si: size of the process

For example, in a system with 70 frames, if there is a process of 20 kb, and another process of 127kb:

First process: aframes = (20 / 147 ) * 70 = 9 frames

Second process: aframes = (127 / 147 ) * 70 =  60 frames

As can be seen, the main advantage of proportional allocation is that each process is given frames according to their needs, instead of equally. This method provides a much better allocation of frames.

# Global vs Local Allocation
The number of frames you have allocated to a process can dynamically change depending on whether you are using global or local replacement for replacing pages.

## Global replacement
Global replacement allows a process to select a frame from the set of all frames, even if that frame is being used by another process. One advantage of this method is that high priority processes can take frames from lower priority processes. This gives the advantage of greater system throughput since processes will generally have the frames they need at all times. A disadvantage of this method is that a process cannot control its own page-fault rate. The set of pages in memory for a process will depend on the paging behaviors of other processes as well. This may lead to different performance of a process due to external factors.

## Local replacement
In local replacement, each process may only select frames from its own set of allocated frames. The advantage of local replacement is that the set of pages in memory for a process is only affected by the paging behavior of that process. The main disadvantage of this method is that if a high priority process needs more frames, the frames of lower priority processes will not be available to it. Therefore, higher priority processes may be hindered using local replacement.

## Sources
1. [Geeks for Geeks](https://www.geeksforgeeks.org/operating-system-allocation-frames/)
2. Operating System Concepts (9th Ed) - Gagne, Silberschatz, and Galvin. Chapter 8.5