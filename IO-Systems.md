## IO Systems
#### Updated: 27 Mar 2020 @ 1527
<sup>Updated By: Corbin Matamoros</sup>

### Definition: 

The operating system management of all input and output devices, such as monitors, mice, disk drives, speakers, and USB devices. 

### Description:

A device - storage, communications, user-interface, or other - connects to the computer via buses and ports. Now, there are two ways the device can communicate with the computer: registers and memory mapping. Registers are linked to ports and have one of four characteristics: data-in (from the device to the host), data-out (from the host to the device), status (device state read by the host), and control (issuing commands to device from the host). Memory mapping is a preferred solution for devices that transition big chunks of data. In this mode, the processor assigns some of its address space for use by the device, to which the device will read and write. 

### Sources:
1. [UIC](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/13_IOSystems.html)