## 
#### Updated: 7 April 2020 @ 1635
<sup>Updated By: Demi Fasanya</sup>

# Distributed Systems
A distributed system is a system whose components are located on different networked computers, which communicate and coordinate their actions by passing messages to one another. The components interact with one another in order to achieve a common goal. 
The components of a distributed system are called nodes, they are physically separate but linked together using a network. Distributed systems appear to be a single system/computer/machine to an end user.

### Three significant characteristics of distributed systems 
* Concurrency of components
* Lack of a global clock
* Independent failure of components.

Examples of distributed systems vary from client-server models to social media platforms to multiplayer online gaming to peer-to-peer applications.



![Distributed Systems](https://cs2.msutexas.edu/~opsysuser/images/distributedSystems.png)
![Distributed Systems](https://cs2.msutexas.edu/~opsysuser/images/distributedSystems2.png)

## Types of Distributed Systems
The nodes in the distributed systems can be arranged in the form of client/server systems or peer to peer systems.

### Client/Server Systems
In client server systems, the client requests a resource and the server provides that resource. A server may serve multiple clients at the same time while a client is in contact with only one server. Both the client and server usually communicate via a computer network and so they are a part of distributed systems.

### Peer to Peer Systems
The peer to peer systems contain nodes that are equal participants in data sharing. All the tasks are equally divided between all the nodes. The nodes interact with each other as required and share resources. This is also done over a network.


## Advantages of Distributed Systems

* All the nodes in the distributed system are connected to each other. So nodes can easily share data with other nodes.
* More nodes can easily be added to the distributed system i.e. it can be scaled as required. Scaling can be horizontal or vertical.
* Failure of one node does not lead to the failure of the entire distributed system. Other nodes can still communicate with each other.
* Resources like printers can be shared with multiple nodes rather than being restricted to just one.

## Disadvantages of Distributed Systems

* It is difficult to provide adequate security in distributed systems because the nodes as well as the connections need to be secured.
* Some messages and data can be lost in the network while moving from one node to another.
* The database connected to the distributed systems is quite complicated and difficult to handle as compared to a single user system.
* Overloading may occur in the network if all the nodes of the distributed system try to send data at once.


# Source
[Distributed Systems - Tutorials Point](https://www.tutorialspoint.com/Distributed-Systems)

[Distributed Computing - Wikipedia](https://en.wikipedia.org/wiki/Distributed_computing)