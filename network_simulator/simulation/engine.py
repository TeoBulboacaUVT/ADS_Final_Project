"""
Sentinel Network - Simulation Engine
The core loop that coordinates data structures and infection logic.
"""
import pygame
from core.rb_tree.logic import RBTreeLogic
from core.min_heap.logic import MinHeapLogic
from core.min_heap.structure import InfectionEvent
from core.disjoint_set.logic import DisjointSetLogic
from simulation.infection_logic import calculate_latency
from simulation.admin_controller import AdminController
from view.grid_view import draw_grid, draw_nodes, draw_connections, draw_timer
from view.internals_view import InternalsView
from view.ui_components import draw_status_bar
from config import GRID_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT, GLOBAL_SPEED_SYSTEM

class ComputerNode:
    def __init__(self, node_id, gx, gy):
        self.id = node_id
        self.x = gx
        self.y = gy
        self.status = 'CLEAN' # CLEAN, INFECTED, QUARANTINED
    
    @property
    def is_infected(self):
        return self.status == 'INFECTED'

class SimulationEngine:
    def __init__(self):
        self.registry = RBTreeLogic() # IP Registry (RB-Tree)
        self.events = MinHeapLogic()  # Priority Queue (Min-Heap)
        self.network = DisjointSetLogic() # Physical connections (Disjoint Set)
        self.nodes = {} # node_id -> ComputerNode
        self.grid_map = {} # (gx, gy) -> node_id
        self.links = [] # Physical edges (id1, id2)
        self.simulation_clock = 0.0
        self.speed = 1.0
        self.selected_node_id = None
        self.next_node_id = 1
        
        # Admin Controller Integration
        self.admin = AdminController(self)
        
        # UI Internals Panel (Right side, 320px width)
        self.internals_view = InternalsView(pygame.Rect(WINDOW_WIDTH - 320, 20, 300, WINDOW_HEIGHT - 80))
        self.status_msg = "Awaiting deployment..."
        
    def handle_event(self, event):
        """
        Handles events from the user and updates the simulation state.
        Event Types:
            Left-click to deploy/connect, Right-click to infect
            q: Quarantines the selected node
            c: Cleans the selected node
            a: Toggles the admin controller
            1-5: Changes the global speed
            esc: Quits the application
            
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            gx, gy = mx // GRID_SIZE, my // GRID_SIZE
            
            if event.button == 1: # Left Click
                self._handle_left_click(gx, gy)
            elif event.button == 3: # Right Click
                self._handle_right_click(gx, gy)
        
        elif event.type == pygame.KEYDOWN:
            # Global Speed System Integration
            key_name = pygame.key.name(event.key)
            if key_name in GLOBAL_SPEED_SYSTEM:
                self.speed = GLOBAL_SPEED_SYSTEM[key_name]
                self.status_msg = f"Sim Speed: {self.speed}x"
            
            elif event.key == pygame.K_q: # Quarantine
                if self.selected_node_id:
                    self.quarantine_node(self.selected_node_id)
            elif event.key == pygame.K_c: # Clean
                if self.selected_node_id:
                    self.clean_node(self.selected_node_id)
            elif event.key == pygame.K_a: # Admin Toggle
                self.admin.enabled = not self.admin.enabled
                mode_str = "ENABLED" if self.admin.enabled else "DISABLED"
                self.status_msg = f"Automated Admin {mode_str}"

    def _handle_left_click(self, gx, gy):
        """
        Handles left-click events on the grid.
        If a node is selected, creates a network link between the selected node and the next node clicked.
        Otherwise, deploys a new computer node at the clicked position.
        """
        if (gx, gy) in self.grid_map:
            node_id = self.grid_map[(gx, gy)]
            if self.selected_node_id and self.selected_node_id != node_id:
                # Create Union (Disjoint Set) only if not already connected
                if self.network.find_set(self.selected_node_id) != self.network.find_set(node_id):
                    self.network.union(self.selected_node_id, node_id)
                    self.links.append((self.selected_node_id, node_id))
                    self.status_msg = f"Network Link established: {self.selected_node_id} <-> {node_id}"
                    print(f"Connected {self.selected_node_id} and {node_id} at time {self.simulation_clock}")
                self.selected_node_id = None
            else:
                self.selected_node_id = node_id
        else:
            # Add New Computer
            node_id = self.next_node_id
            self.next_node_id += 1
            new_node = ComputerNode(node_id, gx, gy)
            self.nodes[node_id] = new_node
            self.grid_map[(gx, gy)] = node_id
            
            # Register in RB-Tree
            self.registry.insert(node_id)

            # Add to Disjoint Set
            self.network.make_set(node_id)
            self.status_msg = f"Deployed Node {node_id}. IP Registry updated."
            print(f"Added Computer {node_id} at {gx, gy} at time {self.simulation_clock}")

    def _handle_right_click(self, gx, gy):
        """
        Handles right-click events on the grid.
        If a node is selected, infects it.
        """
        if (gx, gy) in self.grid_map:
            node_id = self.grid_map[(gx, gy)]
            self.infect_node(node_id)

    def infect_node(self, node_id):
        """
        Infects the given node and schedules the spread of the infection.
        """
        node = self.nodes.get(node_id)
        if node and node.status == 'CLEAN':
            node.status = 'INFECTED'
            self.status_msg = f"WARNING: Node {node_id} breached. Scheduling spread."
            self._schedule_spread(node_id)

    def _schedule_spread(self, source_id):
        """
        Schedules the spread of the infection to direct physical neighbors.
        Iterates through established links to find immediate connections.
        Complexity: O(E) where E is the number of links.
        """
        source_node = self.nodes[source_id]
        
        # Find all direct neighbors in the links list
        for u, v in self.links:
            target_id = None
            if u == source_id:
                target_id = v
            elif v == source_id:
                target_id = u
                
            if target_id is not None:
                target_node = self.nodes[target_id]
                if target_node.status == 'CLEAN':
                    delay = calculate_latency(source_node, target_node)
                    event_time = self.simulation_clock + delay
                    # InfectionEvent(time, target_id, source_id, start_time)
                    self.events.insert(InfectionEvent(event_time, target_id, source_id, self.simulation_clock))

    def quarantine_node(self, node_id):
        """
        Quarantines the given node and removes it from the IP Registry.
        Uses a flip-flop state check to prevent duplicate deletions.
        """
        if node_id in self.nodes:
            node = self.nodes[node_id]
            if node.status == 'QUARANTINED':
                self.status_msg = f"Node {node_id} is already quarantined."
                return

            node.status = 'QUARANTINED'
            node_to_del = self.registry.search(node_id)
            if node_to_del != self.registry.NIL:
                self.registry.delete(node_to_del)
                
            self.status_msg = f"Quarantined Node {node_id} (Registry update)"
            print(f"Quarantined {node_id} at time {self.simulation_clock}")

    def clean_node(self, node_id):
        """
        Cleans the given node and restores it to the IP Registry if it was quarantined.
        Prevents duplicate entries in the RB-Tree registry.
        """
        if node_id in self.nodes:
            node = self.nodes[node_id]
            if node.status == 'CLEAN':
                self.status_msg = f"Node {node_id} is already clean."
                return
            
            # If it was quarantined, it's missing from the registry; restore it.
            # If it was infected, it's already in the registry; just change status.
            was_quarantined = (node.status == 'QUARANTINED')
            node.status = 'CLEAN'
            
            if was_quarantined:
                self.registry.insert(node_id)
                self.status_msg = f"Restored Node {node_id} to IP Registry"
            else:
                self.status_msg = f"Cleaned Node {node_id} (Registry remains active)"
                
            print(f"Cleaned {node_id} at time {self.simulation_clock}")

    def update(self, dt):
        """
        Updates the simulation state.
        dt: delta time (time since last update)
        """
        self.simulation_clock += dt * self.speed
        
        # Update Admin Controller
        self.admin.update(dt)
        
        while True:
            next_event = self.events.peek()
            if next_event and next_event.time <= self.simulation_clock:
                event = self.events.extract_min()
                # Elements are InfectionEvent objects
                self.infect_node(event.target_id)
            else:
                break

    def draw(self, surface):
        """
        Draws the simulation state on the given surface.
        """
        # Draw the network on the left side
        network_surface = pygame.Surface((WINDOW_WIDTH - 340, WINDOW_HEIGHT))
        draw_grid(network_surface)
        
        # Draw all connections
        draw_connections(network_surface, self.links, self.nodes, self.events, self.simulation_clock)
        draw_nodes(network_surface, list(self.nodes.values()))
        
        # Draw Admin Visuals (Scanner)
        self.admin.draw(network_surface)
        
        # Draw Real-Time Clock
        draw_timer(network_surface, self.simulation_clock)
        
        # Draw selection highlight on network_surface
        if self.selected_node_id:
            node = self.nodes[self.selected_node_id]
            rect = pygame.Rect(node.x * GRID_SIZE, node.y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(network_surface, (0, 255, 255), rect, 2)
            
        surface.blit(network_surface, (0, 0))
        
        # Draw Internals Panel
        self.internals_view.draw(surface, self.registry, self.events)
        
        # Draw Status Bar
        draw_status_bar(surface, self.status_msg, self.admin.enabled)
