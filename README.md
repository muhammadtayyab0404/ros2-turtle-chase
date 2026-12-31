<div align="center">

# 🐢 ROS 2 Turtle Chase

### Autonomous Target Pursuit & Real-Time Motion Control

![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-22314E?style=for-the-badge&logo=ros&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Turtlesim](https://img.shields.io/badge/Simulation-Turtlesim-2EA44F?style=for-the-badge)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-7952B3?style=for-the-badge)

A ROS 2-based autonomous pursuit simulation demonstrating multi-node
communication, real-time pose tracking, feedback control, and autonomous decision-making.

[Overview](#overview) •
[Demo](#demo) •
[Features](#features) •
[Architecture](#architecture) •
[Installation](#installation) •
[Future Improvements](#future-improvements)

</div>

---

## Overview

ROS 2 Turtle Chase is a robotics simulation developed using **ROS 2 Jazzy, Python, and Turtlesim**.

The project demonstrates how an autonomous agent tracks and pursues a dynamically moving target using real-time positional feedback and velocity control.

A target turtle is spawned at a random location and moves independently.
The autonomous chaser continuously monitors the target's position,
adjusts its orientation and velocity, and attempts to capture it.

Each successful capture increments a score displayed through a
Tkinter-based graphical interface.

The project explores fundamental concepts in robotics, autonomous systems,
and feedback-based motion control.

---

## Demo

### 01 — Simulation Environment

<div align="center">

<img width="1892" height="1021" alt="Screenshot from 2027-01-01 02-13-07" src="https://github.com/user-attachments/assets/3ff3b38f-4ee0-467d-a25c-22154ebf7b97" />

</div>

### 02 — Autonomous Target Pursuit

<div align="center">

<img width="1892" height="1021" alt="Screenshot from 2027-01-01 02-13-49" src="https://github.com/user-attachments/assets/764bcf81-9e4d-4c3a-8730-4173368492ed" />

</div>

### 03 — Real-Time Score Display

<div align="center">

<img width="772" height="563" alt="Screenshot from 2027-01-01 02-14-32" src="https://github.com/user-attachments/assets/677f279a-8004-4814-8a9a-5c043471c46f" />

</div>

---

## Features

- 🐢 **Dynamic Turtle Spawning**  
  Generates a target turtle with a randomized name and starting position.

- 🎯 **Autonomous Target Pursuit**  
  Continuously follows a moving target using positional feedback.

- 📡 **Real-Time Pose Tracking**  
  Monitors the position and orientation of both turtles through ROS 2 topics.

- ⚙️ **Velocity Control**  
  Controls linear and angular velocities to navigate toward the target.

- 🔄 **Random Target Movement**  
  Creates a dynamic environment with unpredictable target movement.

- 📐 **Distance-Based Catch Detection**  
  Determines successful captures using Euclidean distance.

- 🏆 **Live Scoring System**  
  Updates the score whenever the target is successfully captured.

- 🖥️ **Graphical User Interface**  
  Displays simulation scores through a Tkinter-based interface.

- 🧩 **Modular Node Architecture**  
  Separates responsibilities across multiple ROS 2 nodes.

---

## Technology Stack

| Technology | Purpose |
|------------|---------|
| ROS 2 Jazzy | Robotics middleware |
| Python 3 | Application development |
| Turtlesim | 2D robotic simulation |
| rclpy | ROS 2 Python client library |
| Tkinter | Graphical user interface |
| geometry_msgs | Velocity commands |
| turtlesim_msgs / turtlesim | Pose information and spawning services |
| Colcon | Workspace build management |
| Ubuntu | Development environment |
| Git & GitHub | Version control |

---

## Architecture

The system follows a modular ROS 2 architecture in which individual
nodes communicate through topics and services.

```mermaid
flowchart TD

    A[Spawn Node] -->|Spawn Service| B[Turtlesim]
    C[Random Movement Node] -->|Velocity Commands| B

    B -->|Target Pose| D[Chase Controller]
    B -->|Chaser Pose| D

    D --> E[Distance Calculation]
    E --> F{Target Caught?}

    F -->|No| G[Motion Controller]
    G -->|Linear and Angular Velocity| B

    F -->|Yes| H[Score Update]
    H --> I[Tkinter GUI]
```

### Node Responsibilities

| Component | Responsibility |
|-----------|----------------|
| Spawn Node | Creates a randomly positioned target |
| Movement Node | Generates random target movement |
| Chase Controller | Tracks and pursues the target |
| Score System | Detects captures and maintains the score |
| GUI | Displays the current score |

---

## ROS 2 Communication

### Topics and Services

| Interface | Type | Description |
|-----------|------|-------------|
| `/turtle1/pose` | `turtlesim/msg/Pose` | Chaser position and orientation |
| `/<target_name>/pose` | `turtlesim/msg/Pose` | Target position and orientation |
| `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | Chaser velocity commands |
| `/<target_name>/cmd_vel` | `geometry_msgs/msg/Twist` | Target velocity commands |
| `/spawn` | `turtlesim/srv/Spawn` | Creates a new turtle |

### Communication Concepts

- Publishers and Subscribers
- Service Clients
- Asynchronous Callbacks
- Multi-node Communication
- ROS 2 Executors
- Feedback-Based Control

---

## Mathematical Foundation

### 1. Euclidean Distance

The distance between the autonomous chaser and the target is calculated using:

$$
d = \sqrt{(x_t-x_c)^2+(y_t-y_c)^2}
$$

Where:

- $x_t, y_t$ represent the target position.
- $x_c, y_c$ represent the chaser position.
- $d$ represents the distance between both turtles.

### 2. Desired Heading

The desired direction toward the target can be calculated using:

$$
\theta_d = \operatorname{atan2}(y_t-y_c,\ x_t-x_c)
$$

### 3. Angular Error

The difference between the desired heading and the current orientation is:

$$
e_\theta = \theta_d-\theta_c
$$

The angular error can be normalized to the range
$[-\pi,\pi]$ to select the shortest turning direction.

### 4. Catch Detection

A successful capture occurs when the distance falls below
a predefined threshold.

$$
d < d_{threshold}
$$

Once the condition is satisfied, the scoring system registers a capture.

---

## Autonomous Control Workflow

```mermaid
flowchart TD

    A[Start Simulation] --> B[Spawn Target Turtle]
    B --> C[Initialize Random Movement]
    C --> D[Read Turtle Positions]
    D --> E[Calculate Distance]
    E --> F{Within Catch Threshold?}

    F -->|No| G[Calculate Desired Heading]
    G --> H[Adjust Angular Velocity]
    H --> I[Publish Velocity Commands]
    I --> D

    F -->|Yes| J[Increment Score]
    J --> K[Update GUI]
    K --> D
```

---

## Installation

### Prerequisites

Ensure the following dependencies are installed:

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- Colcon
- Git

### 1. Install Dependencies

```bash
sudo apt update

sudo apt install -y \
    ros-jazzy-turtlesim \
    python3-tk \
    python3-colcon-common-extensions
```

### 2. Clone the Repository

```bash
git clone https://github.com/muhammadtayyab0404/ros2-turtle-chase.git
```

```bash
cd ros2-turtle-chase
```

### 3. Source ROS 2

```bash
source /opt/ros/jazzy/setup.bash
```

### 4. Build the Workspace

```bash
colcon build --packages-select robot_catch
```

### 5. Source the Workspace

```bash
source install/setup.bash
```

---

## Running the Simulation

### Terminal 1 — Start Turtlesim

```bash
source /opt/ros/jazzy/setup.bash

ros2 run turtlesim turtlesim_node
```

### Terminal 2 — Run the Application

Open another terminal inside the project directory.

```bash
source /opt/ros/jazzy/setup.bash

source install/setup.bash
```

List the available executables:

```bash
ros2 pkg executables robot_catch
```

Run the appropriate executable using:

```bash
ros2 run robot_catch EXECUTABLE_NAME
```

Replace `EXECUTABLE_NAME` with the executable returned by the previous command.

If separate executables are registered, launch the required nodes
in individual terminals.

---

## Debugging and Visualization

Useful commands for inspecting the ROS 2 communication system.

### List Active Nodes

```bash
ros2 node list
```

### List Available Topics

```bash
ros2 topic list
```

### Monitor Turtle Position

```bash
ros2 topic echo /turtle1/pose
```

### Monitor Velocity Commands

```bash
ros2 topic echo /turtle1/cmd_vel
```

### Inspect Available Services

```bash
ros2 service list
```

### Visualize the ROS 2 Graph

```bash
rqt_graph
```

---

## Project Structure

```text
ros2-turtle-chase/
│
├── src/
│   └── robot_catch/
│
├── .gitignore
└── README.md
```

Generated workspace directories such as `build/`, `install/`,
and `log/` are excluded from version control.

---

## Key Learning Outcomes

This project provides practical experience with:

- ROS 2 application development
- Autonomous agent behavior
- Multi-node system design
- Publisher-subscriber communication
- ROS 2 service integration
- Real-time positional feedback
- Mathematical motion control
- Linear and angular velocity control
- Event-driven programming
- GUI integration with robotics applications

---

## Future Improvements

- [ ] ROS 2 parameter-based configuration
- [ ] Single-command launch files
- [ ] Custom ROS 2 messages and services
- [ ] Multiple autonomous targets
- [ ] Nearest-target selection algorithm
- [ ] PID-based motion control
- [ ] Obstacle avoidance
- [ ] TF2 coordinate transformations
- [ ] Gazebo simulation integration
- [ ] LiDAR-based environmental perception
- [ ] Reinforcement learning-based pursuit

---

## Related Projects

| Project | Description |
|---------|-------------|
| [ROS 2 Turtlesim](https://github.com/muhammadtayyab0404/ros2-turtlesim) | Fundamentals of ROS 2 communication and robot control |
| [ROS 2 Turtle Chase](https://github.com/muhammadtayyab0404/ros2-turtle-chase) | Autonomous pursuit and feedback-based motion control |

---

## Author

<div align="center">

### Muhammad Tayyab

**Computer Science | Artificial Intelligence | Robotics | Autonomous Systems**

Exploring intelligent robotic systems through simulation,
autonomous navigation, computer vision, and machine learning.

[![GitHub](https://img.shields.io/badge/GitHub-muhammadtayyab0404-181717?style=for-the-badge&logo=github)](https://github.com/muhammadtayyab0404)

</div>

---

<div align="center">

Built with Python, ROS 2 and a passion for autonomous robotics.

⭐ If you find this project interesting, consider giving it a star!

</div>
