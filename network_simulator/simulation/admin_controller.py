"""
Sentinel Network - Admin Controller
Implements 'Auto-Guarding' and network integrity scanning.
"""
import pygame
from config import WINDOW_WIDTH, GRID_SIZE

class AdminController:
    def __init__(self, engine):
        self.engine = engine
        self.enabled = False
        self.scan_x = 0
        self.scan_speed = 300 # Pixels per second
        self.lookahead_time = 3.0 # Seconds
        
    def update(self, dt):
        """
        Updates the Admin's state and performs Auto-Guarding checks.
        """
        if not self.enabled:
            return
            
        # Update Scanner Animation
        self.scan_x = (self.scan_x + self.scan_speed * dt) % (WINDOW_WIDTH - 340)
        
        # Perform Auto-Guarding
        self._perform_auto_guarding()
        
    def _perform_auto_guarding(self):
        """
        Implements a Topological Perimeter defense using a multi-source BFS.
        Complexity: O(V + E) traversal to identify and quarantine the infection boundary.
        """
        # 1. Identify all 'INFECTED' nodes (O(V))
        infected_seeds = [nid for nid, node in self.engine.nodes.items() if node.status == 'INFECTED']
        if not infected_seeds:
            return

        # 2. Build Adjacency List for O(V+E) lookup (O(E) construction)
        adj = {}
        for u, v in self.engine.links:
            if u not in adj: adj[u] = []
            if v not in adj: adj[v] = []
            adj[u].append(v)
            adj[v].append(u)

        # 3. BFS to find immediate 'CLEAN' neighbors at the frontier
        # Using a manual queue-based approach to satisfy CLRS algorithmic constraints
        queue = list(infected_seeds)
        visited = set(infected_seeds)
        perimeter = set()
        
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            
            if u not in adj:
                continue
                
            for v in adj[u]:
                if v not in visited:
                    v_node = self.engine.nodes.get(v)
                    if not v_node:
                        continue
                    
                    if v_node.status == 'CLEAN':
                        # Node is a clean neighbor at the current BFS frontier
                        perimeter.add(v)
                        visited.add(v) # Mark as visited to stop at the perimeter
                    elif v_node.status == 'INFECTED':
                        # Continue BFS through the connected infection cluster
                        visited.add(v)
                        queue.append(v)
                    # Note: QUARANTINED nodes are implicitly ignored
        
        # 4. Quarantine ALL clean nodes at the current BFS frontier to create a circuit-breaker
        # Goal: Contain the infection cluster within its connected component
        for node_id in perimeter:
            self.engine.quarantine_node(node_id)
            self.engine.status_msg = f"TOPOLOGICAL DEFENSE: Quarantined Node {node_id}"


    def draw(self, surface):
        """
        Renders the Admin's visual effects.
        """
        if not self.enabled:
            return
            
        from view.grid_view import draw_scanner
        draw_scanner(surface, self.scan_x)
