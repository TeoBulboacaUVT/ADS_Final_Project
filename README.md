# Sentinel: Network Simulator

## Project Description & Functionality

The project is a network infection simulator. PCs are placed on a grid, and they are connected to each other. When a PC is right-clicked, it gets infected. It is marked as such and the infection spreads to all of the PCs directly connected to it. If the infection reaches another PC, the cycle repeats until the entire network is infected. The user can infect a PC, quarantine a PC (making it immune to infection), clean it (to bring it back into the network), and activate an admin bot that quarantines nodes automatically.

The simulation utilizes abstract visual elements (including neon color-coded node states, highlights, and sweepwing scan lines) to visualize the infection live on a coordinate grid.

---

## General Project Structure

The project uses a modular architecture, organized as follows:

*   `network_simulator/core/`: Contains the manually implemented core data structures, maintaining a strict separation between internal representation (`structure.py`) and algorithms/functions (`logic.py`):
    *   `rb_tree/`: Red-Black Tree implementation for the IP Registry.
    *   `disjoint_set/`: Disjoint Set implementation for sub-network cycle prevention and connection tracking.
    *   `min_heap/`: Min-Heap implementation for the infection timeline and priority scheduling.
*   `network_simulator/simulation/`: Contains the game engine logic for the infections and admin bot:
    *   `engine.py`: Orchestrates the simulation loop, event updates, and coordinate mappings.
    *   `infection_logic.py`: Calculates network latencies and propagation delays.
    *   `admin_controller.py`: Implements automated system monitoring and the containment routine.
*   `network_simulator/view/`: Pygame user interface elements, visualizers for the RB-Tree and Min-Heap structures, and the interactive network grid.

---

## Data Structures

### RB-Tree

The PCs are stored in an RB-Tree based on their IP addresses, which are generated in a `192.1.1.index` format. The last digit is the index (the `node_id` of the PC) for the RB-Tree node itself.

Security functionalities are also simulated:
*   **Quarantining (Q):** When pressing `Q`, the selected node is quarantined. Functionally, it is deleted from the RB-Tree registry and ignored for future infections.
*   **Cleaning (C):** When pressing `C`, the selected node is cleaned. Its status is restored, and it is inserted back into the RB-Tree registry, allowing it to be infected again.

All operations on the RB-Tree (insertion, deletion, search, minimum, successor) are manually implemented based on the course pseudocode, ensuring strict compliance with tree balance rules via rotations and fixups:
*   **Insertion Fixup:** Restores properties when a new node is inserted. Time complexity: $O(\log n)$.
*   **Deletion Fixup:** Restores properties when a node is removed. Time complexity: $O(\log n)$.

#### Automated Admin Bot
The quarantining functionality has been automated by means of an admin bot. The bot scans the network for active infections and sweeps the grid. When an infection is detected, the admin bot automatically quarantines immediate clean neighbors to act as a circuit breaker and stop the spread.

Functionally, this is implemented as a **Multi-Source Breadth-First Search (BFS)** running in $O(V + E)$ time. The bot:
1. Identifies all infected nodes as search seeds.
2. Builds an adjacency list of physical connections.
3. Performs a BFS traversal, identifying any `CLEAN` nodes adjacent to infected ones.
4. Automatically quarantines all nodes on this list, preventing the infection from reaching the rest of the connected sub-network.

---

### Disjoint Set

The sub-networks created by a user are stored inside disjoint sets, and they are acyclical, since the possibility of connecting any PC to any PC became too computationally intensive when infecting a node due to the rendering of the infection and the operations to the min-heap.

The PCs are stored in a disjoint set, so if 2 PCs are connected, a third will only be connected to one of them—there are no redundant connections. 

#### Connection and Cycle Prevention
When the user attempts to link two nodes ($u$ and $v$):
1. The engine checks if `find_set(u) == find_set(v)`.
2. If they are in the same set, the connection is rejected to prevent cycles.
3. If they belong to different sets, a `union(u, v)` operation is performed, merging the two sets, and the physical link is established.

#### Algorithmic Features
The Disjoint Set algorithms are manually implemented
*   **Union by Rank:** Keeps the tree depth minimized by linking the root of the tree with smaller rank to the root of the tree with larger rank.
*   **Path Compression:** Flattens the structure during `find_set` operations by making every visited node point directly to the root.
*   **Time Complexity:** Amortized complexity of $O(\alpha(n))$ per operation, where $\alpha$ is the inverse Ackermann function.

---

### Min-Heap

When a node is infected, a min-heap is created to show the timeline of the infection.

The next node to be infected is the root of the min-heap, and it is popped when it gets infected. The nodes that it will in turn infect are inserted at the bottom of the min-heap. The index through which the min-heap nodes are created is the geometric distance between the nodes, computed in the background since all nodes on the grid have x and y coordinates. This way the infection is easy to track in order and the nodes are popped and inserted live as the infection spreads.

#### Distance and Latency Formula
The scheduled execution time for an infection event is computed as:
$$\text{Scheduled Time} = \text{Current Simulation Clock} + \text{Latency}$$

The latency (propagation delay) is calculated using the Euclidean distance:
$$\text{Latency} = \frac{\max(\text{Distance}, 0.5)}{\text{SPEED\_MULTIPLIER}}$$
$$\text{Distance} = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

#### Algorithmic Details
*   **Min-Heapify:** Restores the heap properties in $O(\log n)$ time.
*   **Insert:** Inserts a new event in $O(\log n)$ time by appending a placeholder element ($\infty$) and performing `decrease_key` to float the event to its correct chronological position.
*   **Extract Min:** Pops the root element (next chronologically scheduled event) and performs `min_heapify` to rebalance the heap in $O(\log n)$ time.

---

## Running Guide

After downloading the project, navigate to the project root directory and run the following commands:

1.  **Set up the Virtual Environment (Recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r network_simulator/requirements.txt
    ```

3.  **Run the Simulation:**
    ```bash
    python network_simulator/main.py
    ```

---

### Controls

| Input | Action |
| :--- | :--- |
| **Left-Click (empty space)** | Deploys a new computer node and registers it in the system registry. |
| **Left-Click (existing node)** | Selects the node (indicated by a cyan border highlight). Click another node to link them. |
| **Right-Click (existing node)**| Breaches/infects the node, initiating the spread timeline. |
| **Q Key** | Quarantines the selected node (functionally deletes it from the RB-Tree and prevents infection). |
| **C Key** | Cleans the selected node (restores status and inserts it back into the RB-Tree registry). |
| **A Key** | Toggles the automated Admin Bot (sweeps the grid and quarantines frontiers automatically). |
| **1 – 5 Keys** | Adjusts the simulation speed multiplier ($0.1\times$, $0.5\times$, $1.0\times$, $5.0\times$, $10.0\times$). |
| **ESC Key** | Exits the simulation window. |
