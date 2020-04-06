## Demand Paging
#### Updated: 06 Apr 2020 @ 1730
<sup>Updated By: sai chand kilari</sup>


The process of loading the page into memory on demand (whenever page fault occurs) is known as demand paging.

The process includes the following steps :

1)If CPU try to refer a page that is currently not available in the main memory, it generates an interrupt indicating memory access fault.

2)The OS puts the interrupted process in a blocking state. For the execution to proceed the OS must bring the required page into the memory.

3)The OS will search for the required page in the secondary memory.

4)The required page will be brought from secondary memory to main memory. The page replacement algorithms are used for the decision making of swapping the page to main memory.

5)The page table will updated accordingly.

6)The signal will be sent to the CPU to continue the program execution and it will place the process back into ready state.

![](https://www.tutorialspoint.com/operating_system/images/demand_paging.jpg)