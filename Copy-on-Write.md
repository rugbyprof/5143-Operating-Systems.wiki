## Copy-on-Write
#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: Whoever Authored Page</sup>
### Copy-On-Write

Copy-on-write works by allowing the parent and child processes initially to share the same pages. These shared pages are marked as copy-on-write pages, meaning that if either process writes to a shared page, a copy of the shared page is created.

When the copy-on-write technique is used, only the pages that are modified by either process are copied; all unmodified pages can be shared by the parent and child processes that only pages that can be modified need be marked as copy-on-write. Pages that cannot be modified (pages containing executable code) can be shared by the parent and child. Copy-on-write is a common technique used by several operating systems, including Windows XP, Linux, and Solaris

Before process 1 modifies page C.
![image of COW](https://cs2.msutexas.edu/~opsysuser/images/copyOnWrite.png)

After process 1 modifies page C.
![image of COW2](https://cs2.msutexas.edu/~opsysuser/images/copyOnWrite2.png)

Operating systems typically allocate these pages using a technique known as zero-fill-on-demand. Zero-fill-on-demand pages have been zeroed-out before being allocated, thus erasing the previous contents.