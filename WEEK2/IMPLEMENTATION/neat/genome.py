import math

def activation(x: float) -> float:
    return 2 / (1 + math.exp(-4.9 * x)) - 1

from neat.genes import ConnectionGene, NodeGene
from neat.innovation import InnovationTracker
from collections import deque

class Genome:
    def __init__(self):
        self.nodes: dict[int, NodeGene] = {}
        self.connections: dict[int, ConnectionGene] = {}  # keyed by innovation
        self.fitness: float = 0.0

    @classmethod
    def minimal(
        cls, tracker: InnovationTracker, num_inputs: int, num_outputs: int
    ) -> "Genome":
        """Create a genome with only the input, bias and output nodes the
        tracker reserved, and no connections."""
        genome = cls()
        for i in range(num_inputs):
            genome.nodes[i] = NodeGene(i, "input")
        genome.nodes[tracker.bias_id] = NodeGene(tracker.bias_id, "bias")
        for out_id in tracker.output_ids:
            genome.nodes[out_id] = NodeGene(out_id, "output")
        return genome

    def copy(self) -> "Genome":
        """Return a deep copy: new node and connection gene objects, same
        values. Mutating the copy must not affect the original."""
        genome = Genome()
        genome.fitness = self.fitness
        genome.nodes = {
            node_id: NodeGene(node.id, node.type) for node_id, node in self.nodes.items()
        }
        genome.connections = {
            innov: conn.copy() for innov, conn in self.connections.items()
        }
        return genome

    def would_create_cycle(self, in_node: int, out_node: int) -> bool:

        """
            We didnt discuss this function  in the primer.
            But then, why are we discussing this fucntion now?
            Why do we need to check if a cycle doesn't get created in the network?
            (think.) (answer provided in minimal-hints.md)
            Hint for later sections: This function gets called in some functions.
        """

        """Return True if adding a connection in_node -> out_node would create
        a cycle in the network graph. Considers enabled connections only.
        Self-loops (in_node == out_node) count as cycles."""
        # ===== YOUR CODE HERE =====
        if in_node == out_node:
            return True
        queue = deque([out_node])
        visited = {out_node}
        while queue:
            current = queue.popleft()
            if current == in_node:
                return True
            for conn in self.connections.values():
                if conn.enabled and conn.in_node == current:
                    neighbor = conn.out_node
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
        return False
        # ==========================


    def activate(self, inputs: list[float]) -> list[float]:
        """Run the network on inputs (bias = 1.0 added automatically).
        Return output node values, ordered by output node id.
        Raise ValueError if len(inputs) != number of input nodes."""
        # ===== YOUR CODE HERE =====
        input_ids = sorted(
            node_id for node_id, node in self.nodes.items()
            if node.type == "input"
        )
        if len(inputs) != len(input_ids):
            raise ValueError("Incorrect number of inputs")
        values = {
            node_id: value
            for node_id, value in zip(input_ids, inputs)
        }
        for node_id, node in self.nodes.items():
            if node.type == "bias":
                values[node_id] = 1.0
        indegree = {node_id: 0 for node_id in self.nodes}
        for conn in self.connections.values():
            if conn.enabled:
                indegree[conn.out_node] += 1
        queue = deque(
            node_id for node_id in self.nodes
            if indegree[node_id] == 0
        )
        order = []
        while queue:
            current = queue.popleft()
            order.append(current)
            for conn in self.connections.values():
                if conn.enabled and conn.in_node == current:
                    indegree[conn.out_node] -= 1
                    if indegree[conn.out_node] == 0:
                        queue.append(conn.out_node)
        if len(order) != len(self.nodes):
            raise ValueError("Network contains a cycle")
        for node_id in order:
            if self.nodes[node_id].type in ("input", "bias"):
                continue
            total = 0.0
            for conn in self.connections.values():
                if conn.enabled and conn.out_node == node_id:
                    total += values[conn.in_node] * conn.weight
            values[node_id] = activation(total)
        output_ids = sorted(
            node_id for node_id, node in self.nodes.items()
            if node.type == "output"
        )
        return [values[node_id] for node_id in output_ids]
        # ==========================
