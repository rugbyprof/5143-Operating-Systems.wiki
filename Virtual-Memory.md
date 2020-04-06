## Virtual Memory
#### Updated: 05 March 2020 @ 1900
<sup>Updated By: Ladelle Augustine</sup>

# What Is Virtual Memory?
   **Virtual memory** also known as **virtual storage** is a memory management technique of an operating system. This uses hardware & software to let the computer compensate for the shortage of physical memory. This is done by **temporarily** transferring data from random access memory (RAM) to disk storage. Virtual address space is increased using active memory in RAM and inactive memory in hard disk drives to create contiguous addresses that hold both the application and its data. This creates an illusion to users of a very large "Main" memory.

<img src="https://cs2.msutexas.edu/~opsysuser/images/picture1virtualaddress.png" >

# How Does Virtual Memory Work?
## Example: 
<img src="https://cs2.msutexas.edu/~opsysuser/images/picture3swapping.png" >

1. Let's say an application is running on your computer, it stores the location of the program threads and other data at a virtual address.
2. During this, the data is actually stored at a physical address in **Random Access Memory** also known as **RAM**. 
3. If at a later time the RAM space is needed more by another process on your computer, then the data can be **swapped** out of RAM aka physical memory into virtual memory.

<img src="https://cs2.msutexas.edu/~opsysuser/images/picture4process.png" >

* What is responsible for keeping track of all data during swaps?
     * The computer's memory manager.
* How does it do that?
     * Maintains a table that maps virtual addresses used by operating systems & applications to the physical address that data is stored in. When data is swapped the table is updated. The given virtual address always points to the correct physical location.
     


## Check Out Background For More Detail: 
* [Background of Virtual Memory](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Background)

# Types of Virtual Memory.
The two most common types of virtual memory are:
  * **Paging**: [**Paging Information**](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Paging)
  * **Segmentation**: [**Segmentation Information**](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Segmentation)

# What Are The Limitations With Virtual Memory? 
  * **Speed**:
      * The use of virtual memory **SLOWS** a computer because data has to be **mapped** between virtual and physical memory. This requires hardware support for address translation.

# How To Increase Virtual Memory In A System?
* Most OS allows users to increase virtual Memory from a configuration page.
<img src="https://cs2.msutexas.edu/~opsysuser/images/pic5windows.png" >

1. **Windows** : 
    * Users can allow the system to manage the amount of Virtual Memory provided dynamically.

<img src="https://cs2.msutexas.edu/~opsysuser/images/macos.png" >

2. **Mac OS**:
    * Users can use the preferences panel to allot virtual memory.


#Terms:
* **Programs** : are collections of logical modules.  
    * Examples of **logical modules**: Global data, stack, heap, functions, classes, namespace etc.
* **Mapping**: The process of translating virtual addresses into real addresses.
* **Paging or Swapping**: The copying of virtual pages from disk to main memory. 

# Sources:
1. [Enterprise Storage ](https://www.enterprisestorageforum.com/storage-hardware/virtual-memory.html)
2. [Geeks for Geeks](https://www.geeksforgeeks.org/virtual-memory-in-operating-system/)
