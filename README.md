
# 🐢 ROS 2 Turtle Chase

### Autonomous Turtle Pursuit Simulation using ROS 2 Jazzy

A ROS 2-based turtle chasing simulation built with **Python and Turtlesim**. The project demonstrates autonomous robot movement, real-time position tracking, random turtle spawning, and target pursuit using ROS 2 communication mechanisms.

The chaser turtle continuously tracks and follows a randomly moving target. Whenever it successfully catches the target, the game score increases and the Tkinter-based GUI displays the updated score.

---

## 📸 Project Screenshots

### 1. Simulation Environment
<img width="1892" height="1021" alt="Screenshot from 2027-01-01 02-13-07" src="https://github.com/user-attachments/assets/3ff3b38f-4ee0-467d-a25c-22154ebf7b97" />


### 2. Autonomous Turtle Chasing
<img width="1892" height="1021" alt="Screenshot from 2027-01-01 02-13-49" src="https://github.com/user-attachments/assets/764bcf81-9e4d-4c3a-8730-4173368492ed" />


### 3. Score Display
<img width="772" height="563" alt="Screenshot from 2027-01-01 02-14-32" src="https://github.com/user-attachments/assets/677f279a-8004-4814-8a9a-5c043471c46f" />


---

## ✨ Features

- **Random Turtle Spawning:** Spawn a turtle at a random position with a randomly selected name.
- **Autonomous Pursuit:** Chaser turtle continuously follows the target based on its real-time position.
- **Random Movement:** Target turtle moves randomly within the simulation environment.
- **Real-Time Pose Tracking:** Subscribe to turtle pose topics to obtain position and orientation.
- **Velocity Control:** Control linear and angular velocity through ROS 2 publishers.
- **Catch Detection:** Calculate the distance between two turtles to detect successful catches.
- **Score System:** Increase the score whenever the chaser catches the target.
- **Tkinter GUI:** Display the current game status and score in a graphical interface.
- **Modular Architecture:** Implement different functionalities using separate ROS 2 nodes.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| ROS 2 Jazzy | Robotics middleware |
| Python 3 | Application development |
| Turtlesim | 2D robot simulation |
| Tkinter | Score display GUI |
| Geometry Messages | Velocity control |
| ROS 2 Topics | Position tracking and communication |
| ROS 2 Services | Turtle spawning and configuration |
| Executors | Managing multiple ROS 2 nodes |

---

## 🏗️ Project Architecture

The project is organized into multiple ROS 2 nodes, each responsible for a specific task.

```text
                    ROS 2 Turtle Chase
                            |
          +-----------------+-----------------+
          |                 |                 |
     Spawn Node        Movement Node       Chase Node
          |                 |                 |
     Random Turtle     Target Movement    Pose Tracking
       Spawning          Controller       & Navigation
          |                 |                 |
          +-----------------+-----------------+
                            |
                     Catch Detection
                            |
                      Score Update
                            |
                       Tkinter GUI
```

### Main Components

| Component | Responsibility |
|---|---|
| `turtle_spawn.py` | Creates a turtle at a random position with a random name. |
| `turtle_random_movement.py` | Controls the target turtle's random movement. |
| `change_pawn_color.py` | Configures the turtle's pen color. |
| `turtle_chase.py` | Implements autonomous pursuit and catch detection. |
| `main.py` | Initializes and manages multiple ROS 2 nodes. |

---

## ⚙️ How It Works

### 1. Random Turtle Spawning

The spawning node uses the ROS 2 `/spawn` service to create a new turtle at a randomly generated position.

The turtle is also assigned a randomly selected name.

### 2. Target Movement

The target turtle moves randomly using velocity commands published to its `/cmd_vel` topic.

### 3. Autonomous Chasing

The chaser subscribes to the pose topics of both turtles:

- Chaser pose: `/<chaser_name>/pose`
- Target pose: `/turtle1/pose`

Using the received coordinates, it calculates the target direction and distance.

### 4. Catch Detection

The distance between the chaser and target is calculated using the Euclidean distance formula:

\[
d = \sqrt{(x_2-x_1)^2+(y_2-y_1)^2}
\]

When the distance falls below the defined threshold of `0.5`, a successful catch is detected.

### 5. Score Update

After a successful catch, the score increases by 10 points and the Tkinter GUI updates the displayed score.

---


## 🚀 Installation & Setup

### Prerequisites

- Ubuntu 24.04
- ROS 2 Jazzy
- Python 3
- Turtlesim package

### 1. Install Turtlesim

```bash
sudo apt update
sudo apt install ros-jazzy-turtlesim
```

### 2. Create a ROS 2 Workspace

```bash
mkdir -p ~/ros_work/src
cd ~/ros_work/src
```

### 3. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ros2-turtle-chase.git
```

### 4. Build the Workspace

```bash
cd ~/ros_work

source /opt/ros/jazzy/setup.bash

colcon build --symlink-install
```

### 5. Source the Workspace

```bash
source install/setup.bash
```

---

## ▶️ Running the Project

Start the Turtlesim simulation:

```bash
ros2 run turtlesim turtlesim_node
```

In another terminal, source your workspace:

```bash
source ~/ros_work/install/setup.bash
```

Run the Turtle Chase application:

```bash
ros2 run robot_catch main
```

> **Note:** Use your actual console script executable name if it differs from `main`. If you have configured a ROS 2 launch file, you can also start the application using `ros2 launch`.

---

## 🧠 ROS 2 Concepts Demonstrated

This project provides practical experience with several important ROS 2 concepts:

- **Nodes:** Modular execution of different robot functionalities.
- **Publishers:** Sending velocity commands to control turtle movement.
- **Subscribers:** Receiving real-time turtle pose information.
- **Topics:** Communication between independently running nodes.
- **Services:** Creating turtles through service requests.
- **Timers:** Executing periodic chase and movement logic.
- **Callbacks:** Handling incoming messages and asynchronous service responses.
- **Executors:** Managing multiple ROS 2 nodes.
- **Launch Files:** Starting multiple components through a unified launch configuration.

---


## ⭐ Support

If you find this project interesting, consider giving it a ⭐ on GitHub!

---
**Built with Python, ROS 2 Jazzy, and Turtlesim.**
