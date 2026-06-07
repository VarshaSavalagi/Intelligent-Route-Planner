# 🚗 Intelligent Route Planner Using Graph Algorithms

## 📌 Project Overview

The **Intelligent Route Planner Using Graph Algorithms** is a Data Structures & Algorithms (DSA) project that simulates how modern navigation systems find optimal routes between locations.

The project models a road network as a weighted graph where:

* Locations are represented as **nodes**
* Roads are represented as **edges**
* Distance and travel time are represented as **weights**

Using graph algorithms such as **BFS, DFS, Dijkstra's Algorithm, and A* Search**, the system computes efficient routes and generates route analytics, reports, and graph visualizations automatically.

This project demonstrates real-world applications of graph theory in navigation systems, logistics, transportation, ride-hailing platforms, and delivery optimization.

---

# 🎯 Problem Statement

Finding the optimal route between two locations is a common problem in:

* Navigation systems
* Ride-sharing applications
* Food delivery platforms
* Logistics and transportation networks
* Smart city infrastructure

The objective of this project is to design and implement a route planning system capable of:

* Finding the shortest route
* Finding the fastest route
* Exploring graph connectivity
* Simulating traffic conditions
* Generating route reports
* Visualizing route networks

---

# 🏗️ System Workflow

```text
Locations
    ↓
Graph Creation
    ↓
Road Network (Weighted Graph)
    ↓
Graph Algorithms
(BFS / DFS / Dijkstra / A*)
    ↓
Optimal Route Calculation
    ↓
Route Analysis
    ↓
Report Generation
    ↓
Graph Visualization
```

---

# 🧠 DSA Concepts Used

This project demonstrates several important Data Structures and Algorithms concepts:

## Graphs

A graph is used to represent the city road network.

```text
Node = Location
Edge = Road
Weight = Distance / Time
```

---

## Adjacency List

The graph is stored using an adjacency list for memory-efficient representation.

Example:

```text
A → B (4), C (2)
B → A (4), D (10)
```

---

## Breadth First Search (BFS)

Used to explore the graph level by level.

Applications:

* Reachability analysis
* Network exploration
* Connectivity checking

Time Complexity:

```text
O(V + E)
```

---

## Depth First Search (DFS)

Used for deep graph traversal.

Applications:

* Path exploration
* Connectivity analysis
* Graph traversal

Time Complexity:

```text
O(V + E)
```

---

## Dijkstra's Algorithm

Used to compute the shortest path in a weighted graph.

Applications:

* Navigation systems
* Route optimization
* GPS systems

Time Complexity:

```text
O((V + E) log V)
```

using a Min Heap.

---

## A* Search Algorithm

An optimized shortest-path algorithm that combines:

* Actual path cost
* Heuristic estimate

Applications:

* Google Maps
* Robot Navigation
* Game Pathfinding

---

## Priority Queue (Min Heap)

Used in Dijkstra's Algorithm to efficiently select the next node with the minimum cost.

Python Library:

```python
heapq
```

---

# ⚙️ Algorithms Implemented

| Algorithm          | Purpose                |
| ------------------ | ---------------------- |
| BFS                | Graph Traversal        |
| DFS                | Graph Traversal        |
| Dijkstra           | Shortest Path          |
| A* Search          | Fastest Route Search   |
| Traffic Simulation | Dynamic Route Analysis |

---

# ✨ Features

### Core Features

✅ Graph Construction Using CSV Dataset

✅ Adjacency List Representation

✅ BFS Traversal

✅ DFS Traversal

✅ Dijkstra Shortest Path

✅ A* Search

✅ Traffic Simulation

✅ Route Analytics

✅ Route Report Generation

✅ Graph Visualization

✅ Alternative Route Suggestions

---

### Automatic Outputs

Whenever the project runs:

* Route report is generated automatically
* Route visualization image is generated automatically
* Route statistics are displayed in terminal

---

# 📂 Project Structure

```text
Intelligent-Route-Planner
│
├── data
│   └── roads.csv
│
├── docs
│
├── images
│   └── route_visualization.png
│
├── outputs
│   └── route_report.txt
│
├── src
│   ├── __init__.py
│   ├── graph.py
│   ├── algorithms.py
│   ├── routes.py
│   ├── traffic.py
│   ├── utils.py
│   └── visualization.py
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

# 🛠️ Technologies Used

## Programming Language

* Python 3.x

## Libraries

* Pandas
* NetworkX
* Matplotlib
* NumPy

---

# ▶️ How To Run

## Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/Intelligent-Route-Planner.git
```

---

## Move Into Project Folder

```bash
cd intelligent-route-planner
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Project

```bash
python main.py
```

---

# 📊 Sample Terminal Output

```text
INTELLIGENT ROUTE PLANNER
============================================================

GRAPH STRUCTURE

A -> ...
B -> ...

BFS
['A', 'B', 'C', 'D', 'E', 'G', 'F']

DFS
['A', 'B', 'C', 'E', 'D', 'F', 'G']

DIJKSTRA ROUTE
['A', 'C', 'E', 'F']

DISTANCE: 10

A* ROUTE
['A', 'C', 'G', 'F']

TIME: 12
```

---

# 📄 Generated Output Files

## Route Report

Generated automatically:

```text
outputs/route_report.txt
```

Contains:

* BFS Result
* DFS Result
* Shortest Path
* Distance Analysis
* Alternative Routes

---

## Graph Visualization

Generated automatically:

```text
images/route_visualization.png
```

Displays:

* Road Network
* Edge Weights
* Highlighted Optimal Route

---

# 🌍 Real-World Applications

This project simulates systems used in:

* Google Maps
* Uber
* Ola
* Swiggy
* Zomato
* Amazon Logistics
* Smart Transportation Systems

Applications include:

* Route Optimization
* Last-Mile Delivery
* Ride Sharing
* Fleet Management
* Logistics Planning
* Navigation Systems

---

# 📈 Future Improvements

Potential enhancements:

* Real-Time Traffic API
* FastAPI Backend
* React Frontend Dashboard
* Leaflet Interactive Maps
* OpenStreetMap Integration
* Multi-Criteria Route Optimization
* EV Route Planning
* Live GPS Tracking

---

# 🎓 Learning Outcomes

By completing this project, I learned:

* Graph Data Structures
* Adjacency List Representation
* BFS and DFS Traversal
* Dijkstra's Algorithm
* A* Search Algorithm
* Priority Queues (Min Heap)
* Route Optimization Techniques
* Graph Visualization
* Software Project Structuring
* GitHub Project Documentation

---

# 👨‍💻 Author

**Varsha Savalagi**



Intelligent Route Planner Using Graph Algorithms
