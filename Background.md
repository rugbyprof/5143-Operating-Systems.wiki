## Background
#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: Whoever Authored Page</sup>

# Virtual Memory Background
In early computers, **ALL** programs running on a computer shared a single physical address space. This resulted in many limitations.

1. running multiple programs, programs have to fit in whatever spot is unoccupied at that moment, leading to memory quickly cutting into inconvenient spans. 
2. Programs could interfere with each other causing unstable and insecure systems.
3. The memory that actually exists on a given machine would not be enough for programs that required more memory.

During the 1960s and early 70s, the technique called Virtual memory was developed that solved those problems.
The idea is memory is considered to be a series of fixed-size units called a page.
  * Sizes consisted of 512 bytes, 2K, 4K, 8K etc. 
Paging mechanism are used to map the virtual addresses available to the  