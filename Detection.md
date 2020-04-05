## Detection
#### Updated: 13 Feb 2020 @ 2320
<sup>Updated By: NagaSubhash Moturu </sup>


Deadlock Detection
Deadlock detection is the process of actually determining that a deadlock exists and identifying the processes and resources involved in the deadlock.
The basic idea is to check allocation against resource availability for all possible allocation sequences to determine if the system is in deadlocked state a. Of course, the deadlock detection algorithm is only half of this strategy. Once a deadlock is detected, there needs to be a way to recover several alternatives exists:
Temporarily prevent resources from deadlocked processes.
Back off a process to some checkpoint allowing preemption of a needed resource and restarting the process at the checkpoint later.
Successively kill processes until the system is deadlock free.
These methods are expensive in the sense that each iteration calls the detection algorithm until the system proves to be deadlock free. The complexity of the algorithm is O(N2) where N is the number of proceeds. Another potential problem is starvation; same process killed repeatedly.
![Deadlock](data:image/png;base64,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)

If a system does not employ either a deadlock prevention or deadlock avoidance algorithm then a deadlock situation may occur. In this case-
Apply an algorithm to examine state of system to determine whether deadlock has has occurred or not.
Apply an algorithm to recover from the deadlock. For more refer- Deadlock Recovery
Deadlock Detection Algorithm/ Bankers Algorithm:
The algorithm employs several time varying data structures:
Available- A vector of length m indicates the number of available resources of each type.
Allocation- An n*m matrix defines the number of resources of each type currently allocated to a process. Column represents resource and resource represent process.
Request- An n*m matrix indicates the current request of each process. If request[i][j] equals k then process Pi is requesting k more instances of resource type Rj.
We treat rows in the matrices Allocation and Request as vectors, we refer them as Allocationi and Requesti.
Steps of Algorithm:
Let Work and Finish be vectors of length m and n respectively. Initialize Work= Available. For i=0, 1, …., n-1, if Requesti = 0, then Finish[i] = true; otherwise, Finish[i]= false.
Find an index i such that both
a) Finish[i] == false
b) Requesti <= Work
If no such i exists go to step 4.
Work= Work+ Allocationi
Finish[i]= true
Go to Step 2.
If Finish[i]== false for some i, 0<=i<n, then the system is in a deadlocked state. Moreover, if Finish[i]==false the process Pi is deadlocked.
For example,
![example](https://media.geeksforgeeks.org/wp-content/uploads/deadlockdetection.jpg)
In this, Work = [0, 0, 0] &
Finish = [false, false, false, false, false]
i=0 is selected as both Finish[0] = false and [0, 0, 0]<=[0, 0, 0].
Work =[0, 0, 0]+[0, 1, 0] =>[0, 1, 0] &
Finish = [true, false, false, false, false].
i=2 is selected as both Finish[2] = false and [0, 0, 0]<=[0, 1, 0].
Work =[0, 1, 0]+[3, 0, 3] =>[3, 1, 3] &
Finish = [true, false, true, false, false].
i=1 is selected as both Finish[1] = false and [2, 0, 2]<=[3, 1, 3].
Work =[3, 1, 3]+[2, 0, 2] =>[5, 1, 5] &
Finish = [true, true, true, false, false].
i=3 is selected as both Finish[3] = false and [1, 0, 0]<=[5, 1, 5].
Work =[5, 1, 5]+[2, 1, 1] =>[7, 2, 6] &
Finish = [true, true, true, true, false].
i=4 is selected as both Finish[4] = false and [0, 0, 2]<=[7, 2, 6].
Work =[7, 2, 6]+[0, 0, 2] =>[7, 2, 8] &
Finish = [true, true, true, true, true].
Since Finish is a vector of all true it means there is no deadlock in this example.


