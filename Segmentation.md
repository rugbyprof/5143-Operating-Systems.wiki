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
## How to access data "d"?
{picture: slide 12}

Using the picture we will go step by step.

### **Step 1**: Identify the segment number & offset.
* The segment number **(1) = Library**.
* The base address **(0x02)** contains the starting physical address where the segment reside in memory.


