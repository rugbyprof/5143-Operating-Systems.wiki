## 
#### Updated: 05 March 2020 @ 1900
<sup>Updated By: Ladelle Augustine</sup>

# Paging Vs. Segmentation
### Before going into segmentation we can take a look back at paging to understand the difference.
In paging, the user's view or perception is not the same as the actual memory. The user's view may be that when executing a program it gets loaded in memory somewhere together, the library required by the program is stored together and the stack is stored together. However, paging divides the program into multiple pages and the same for the library and for the stack. 

Let's look at what paging looks like compared to the user's view. 
{Picture}
Let's look at what segmentation looks like compared to the user's view.
{picture}

# Segmentation
Segmentation supports the user's view or perception. A user's program is divided into a number of segments. The library is loaded in one place, the program is loaded in one place and the stack is loaded in one place. The segment size can range from a few bytes to the MAX size(4GB in 32-bit Intel machines).

# What can Segmentation be used for?
Segmentation can be used to split programs into segments that are more logical.

# Types of Segmentation.
* **Virtual memory segmentation**:
  Each process is divided into a number of segments, not all remain in memory at all times. 
* **Simple Segmentation**:
  Each process is divided into a number of segments and all are loaded into memory at run time, they are not all loaded without interruptions or gaps.

# Example:
## The Question: " What if the user wants to access data "d"?"
{picture: slide 12}
Using the picture we will go step by step on how to do that with segmentation.

### **Step 1**: Identify the segment number, offset and limit.
Break down the information:
1. from the picture a,b,c,d,e,f specifies the offset of segment 1 "Library".
* a = 1st byte.
* b = 2nd byte.
* c = 3rd byte.
* d = 4th byte.
* e = 5th byte.
* f = 6th byte.
* for segment 2 " Stack ": k = 7th byte,l = 8th byte and so on. 

2. All segments are stored in Memory.
* 1st segment is stored at (0x02).
* 2nd segment is stored at (0x0d).
* 3rd segment is stored at (0x12).

This information is stored in the Segment Table.
{picture slide 15}

Below is an example of Segment 1 information.

* The segment number **(1) = Library**.
* The base address **(0x02)** contains the starting physical address where the segment resides in memory.
* The Limit specifies the length **(6)** of the segment.

{picture: slide 13}

### **Step 2**: What do we do with this information to answer the question above?
1. Get the** base address** for **segment 1: (0x02)** we look at **02**.
2. The offset** MUST **be between 0 & the limit of that segment otherwise not valid.
    * **Offset < length & offset > 0**.
        *   ex. Seg. # 1: **(3)** < 6 & **(3)** > 0. 
3. If the 2nd step is completed **without issues**, then **add (+)** base with offset. 
    * **Base address for segment 1** = 02, **Offset** = "**d**" = 3.
       * 02 **+** 3 = **5**.
4. The base address will then be accessed. 
    * So data "d" is accessed at base address 0X**05**.

### Now that we have applied the knowledge with an example lets look at what is happening in a different way. 

