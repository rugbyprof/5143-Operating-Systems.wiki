## Protection And Security
#### Updated: 7 May 2020 @ 1600
<sup>Updated By: Matt Stanley</sup>

# Protection 
Protection refers to mechanisms for controlling the access of programs, processes, or users to the resources defined by a computer system. The main goals of protection are to prevent the mischievous, intentional violation of an access restriction by a user and to ensure that each program uses system resources only in ways the operating system should let them. Protection can also improve reliability by detecting errors at the interfaces between component subsystems.

![](https://cs2.msutexas.edu/~opsysuser/images/protection_ring.png)

# Security
Security in operating systems refers to specified steps or measures used to protect the OS and computer resources from threats, viruses, worms, malware or remote hackers. Unlike protection which is only worried about the internal environment of the computer, security takes into consideration the computer’s external environment as well. Security must be maintained at four levels:

1. Physical
2. Human
3. Operating System
4. Network

## Security violations
We say that a system is secure if its resources are used and accessed as intended under all circumstances. Unfortunately, it is impossible to be totally secure and the operating system must be prepared to deal with security violations such as the following:

Breach of confidentiality – this involves unauthorized reading of data or stealing of information.

Breach of integrity – unauthorized modification of data such as source code of an application.

Breach of availability – this involves unauthorized destruction of data. Web site defacement is a common example of this type of violation.

Theft of service – involves unauthorized use of resources. 

Denial of service – preventing legitimate use of the service. Sometimes, DOS attacks are accidental. 

## Program threats
Many breaches of security occur through the modification of normal processes or even programs written specifically to breach security. Some of these threats are listed below:

Trojan Horse – Trojans are code segments that misuse their environment. They are usually misleading and users are not aware they are malicious until they are executed. Trojans generally allow malicious parties access to information or resources that should only be accessible to the user. In the worst case scenario, the entire system may be controlled. Common examples of trojans include spyware, and fake emails. 

Trap Door(back door)- when the developer of a program or system leaves a hole in the software that only they are capable of using. These are often difficult to detect and can allow the developer access to the program later, even when the exploit is closed. Sometimes, trap doors are the result of debuggers accidentally leaving them in for debugging. Unfortunately, hackers can detect these and exploit them if found.

Logic Bomb – malicious code that is set to activate or “explode” under certain circumstances such as time, or failure of a program user to respond to a command. 

Virus – malicious code that is typically hidden within a legitimate program or website. Viruses are self-replicating and are designed to infect other programs. Viruses are typically obtained through email or when the user downloads infected programs online. 

## System and Network Threats
System and network threats involve the abuse of services and network connections. They create a situation in which operating system resources and user files are misused. 

Worms – worms are malicious processes that use the spawn mechanism to duplicate themselves. The goal of worms is to use their replication to consume system resources and slow down tasks on a system or network. Worms are especially dangerous on networks since they can duplicate themselves among systems and therefore shut down an entire network.

Denial of service – are aimed to disrupt use of a system or facility. DOS attacks can fall into two categories: attacks where they use so many facility resources that no useful work can be done, and attacks that involve disrupting the network of the facility. One common type of DOS attacks are DDOS (Distributed denial of service) attacks. These attacks are launched from multiple sites or sources at once, which makes them extremely difficult to stop.

![](https://cs2.msutexas.edu/~opsysuser/images/cyber.jpg)