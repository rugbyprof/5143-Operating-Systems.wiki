## 
#### Updated: 6 April 2020 @ 2238
<sup>Updated By: Demi Fasanya</sup>

# Deadlock and Starvation
Deadlock and Starvation are situations that both occur when a process cannot get to resources it needs in order to execute.

# **Starvation**
This is a situation where a process is constantly denied a resource it needs to run. This can be due to the type of scheduling algorithm used. For example, when the priority scheduling is used, a process can have a priority that will always be lower than other priorities. Hence this process will be "starved".

A way to overcome starvation is through a process called **aging**.
Aging allows the priority of a process to be gradually increased. If aging is used, this guarantees that no process will indefinitely have a low priority. Every process will eventually get a top priority.

### Some of the common causes of starvation are as follows −

* If a process is never provided the resources it requires for execution because of faulty resource allocation decisions, then starvation can occur.
* A lower priority process may wait forever if higher priority processes constantly monopolize the processor.
* Starvation may occur if there are not enough resources to provide to every process as required.
* If random selection of processes is used then a process may wait for a long time because of non-selection.

### Some solutions that can be implemented in a system to handle starvation are as follows −

* An independent manager can be used for allocation of resources. This resource manager distributes resources fairly and tries to avoid starvation.
* Random selection of processes for resource allocation or processor allocation should be avoided as they encourage starvation.
* The priority scheme of resource allocation should include concepts such as aging, where the priority of a process is increased the longer it waits. This avoids starvation.

# **[Deadlock (please follow link)](https://github.com/rugbyprof/5143-Operating-Systems/wiki/Deadlock)**



# **Sources**
[OS Deadlock and Starvation - Tutorials Point](https://www.tutorialspoint.com/starvation-and-deadlock)