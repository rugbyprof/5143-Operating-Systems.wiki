## File System Interface
#### Updated: 1 Apr 2020 @ 1550
<sup>Updated By: Corbin Matamoros</sup>

### Definition
The File System Interface of a computer is the operating system's collection of functions with which users and programs can access and store data through the computer's integral data storage format, the file. 

### Description
The file is in itself a structured data-type, and it can hold fields, records, and - in Unix - strings of bytes in a certain type (like in Windows, the type is referenced by the file extension), and are organized on a disk in blocks. These collections of data have names and access permissions, aren't deleted when the computer turns off, and can have an internal structure convenient for particular applications. The file system typically supports file creation, deletion, opening, closing, reading, and writing. When a file is opened, the "open file table" holds even more information about it, such as the file pointer, file-open count, and the file access rights. As for security, files can be read only (shared lock), read/write only (exclusive lock), or completely closed down (mandatory lock).

**Figure 1 - Common File Organizations**

<img src="https://cs2.msutexas.edu/~opsysuser/images/fileorgs.png" width="400" alt="Figure 1 - Common File Organizations ">

A file can be accessed in plenty of ways: sequentially, directly, by record, and by index. Sequential access reads bytes one at a time, in order (like reading from magnetic tape); direct access allows random record selection / jumping and querying (meaning we could return to a visited record later); record access implies we are selecting a fixed- or variable-sized record in a file; and indexed access allows records to be searched by fields.

The disks on which files are stored can be divided into partitions, each of which can have its own file system. Multiple disks can even be combined to make one large distributed file system.

Directories store information about other files, such as location and ownership. Picture directories as folders on a Windows PC, but instead think of it as a file that holds a list of names (among other things) of all the files it holds. With this in mind, directories must be searchable, able to have files added and removed from them, able to be queried for files within, and updatable (file information must be modifiable if the file changes). A single-level directory allows files within, but only files with different names. A two-level directory allows multiple users to have their own directory space; the tree-structured directory is an extension of this, where directories can hold directories that hold other directories etc. (this is what we are most familiar with). We are also comfortable with acyclic-graph directories, which allow files to be accessed from multiple locations. 

**Figure 2 - File Directory Elements**

<img src="https://cs2.msutexas.edu/~opsysuser/images/directories.png" width="500" alt="Figure 2 - File Directory Elements">

Mounting a file system means attaching the file system to a directory to make one large tree structure.

**Figure 3 - Tree Structure for Directories**

<img src="https://cs2.msutexas.edu/~opsysuser/images/treedirectory.png" width="400" alt="Figure 3 - Tree Structure for Directories">

If a file is to be shared amongst users, two issues must be tackled: access rights and management of simultaneous access. For UNIX systems, access rights can be changed using `chmod`, and these control who - the owner, the group, or the world - can read, write, and execute a file. Of course, things get more granular than that, meaning users can also control who can know who the file owner is, who can append data to the file, who can change the mode of the file, etc. As for the latter issue, when two or more users have access to a file, the operating system must handle file updates differently. Should the entire file be locked when updating, or should individual records be locked? This gets into mutual exclusion and deadlock, though, so this will not be discussed here. 

### Sources
1. [File-System Interface](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/10_FileSystemInterface.html)
2. [Operating Systems: Internals and Design Principles by William Stallings, 7th edition (all images from here)](https://www.pearson.com/us/higher-education/product/Stallings-Operating-Systems-Internals-and-Design-Principles-7th-Edition/9780132309981.html)
3. [w3 Schools](https://www.w3schools.in/operating-system-tutorial/file-system-interface/)
4. [Ed Lazowska](https://courses.cs.washington.edu/courses/cse451/05sp/lectures/14-fs.pdf)