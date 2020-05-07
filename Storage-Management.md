## 
#### Updated: 7 May 2020 @ 130
<sup>Updated By: Matt Stanley</sup>

# Storage Management

Because main memory is too small to keep all of the data and programs permanently, the computer systems needs to provide a secondary storage to back up main memory. Modern computers use disks as the primary storage medium for information (both programs and data). The file system provides the mechanism for on-line storage of and access to both data and programs residing on the disks. 

![](https://cs2.msutexas.edu/~opsysuser/images/disk.jpg)

In order to make storage convenient for users, the operating system will provide a uniform, logical view of how information is stored. The operating system will abstract from the physical properties of its storage devices files and directories. The operating system will map these files onto disk or other physical media, so they may be physically stored and accessed later. 

Files are collections of related information defined by the file’s creator. These files are mapped by the operating system onto physical devices (disks). In order to make files easier to track and use, the operating system will organize files into directories.

![](https://cs2.msutexas.edu/~opsysuser/images/fileondisk.png)

## Sources 
1. Operating System Concepts (9th Ed) - Gagne, Silberschatz, and Galvin
2. [Padakuu](http://www.padakuu.com/article/179-introduction-to-storage-management)