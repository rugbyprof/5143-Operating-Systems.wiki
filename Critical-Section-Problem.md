## Critical Section Problem
#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: Whoever Authored Page</sup>

Just because a device (or program, in the case of threading) is running multiple processes, doesn't mean that every portion of it's code is sharing resources. In fact, that would take away much of the point of multiprocessing. The **Critical Section** is the portion of the code which accesses a shared resource. The Critical Section Problem is a general term used to refer to the issue of resolving what processes can execute their critical sections and when.

![Critical Section example](https://www.studytonight.com/operating-system/images/critical-section-problem.png)

There are four significant issues to consider in the Critical Section Problem:
* Mutual Exclusion: Two processes cannot access the same shared resource at the same time. Two identical processes (in the case of threading) cannot be in their critical section at the same time.
* Progress: There must be some assurance that waiting times for access to the critical section are not indefinite. In other words, the program must be making progress towards completion.
* Bounds: There must be an upper bound on critical section wait time which is predictable and thus can be accounted for.
* Architecture Neutrality: Generally speaking, solutions to the Critical Section Problem should be applicable to all architectures.

