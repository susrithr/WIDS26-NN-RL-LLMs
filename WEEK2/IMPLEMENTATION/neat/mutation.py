"""NEAT mutations. Every function takes a random.Random as `rng` so tests are repeatable."""
import random

from neat.genes import ConnectionGene, NodeGene
from neat.genome import Genome
from neat.innovation import InnovationTracker

WEIGHT_RANGE = 2.0  # new random weights are uniform in [-2, 2]


def mutate_weights(genome: Genome, rng: random.Random,
                   p_perturb: float = 0.9, step: float = 0.1) -> None:
    """For every connection: with probability p_perturb nudge the weight by
    a uniform amount in [-step, step]; otherwise replace it with a new
    random weight in [-WEIGHT_RANGE, WEIGHT_RANGE]."""
    # ===== YOUR CODE HERE =====
    for conn in genome.connections.values():
        if rng.random() < p_perturb:
            conn.weight += rng.uniform(-step, step)
        else:
            conn.weight = rng.uniform(-WEIGHT_RANGE, WEIGHT_RANGE)
    # ==========================

def mutate_add_connection(genome: Genome, tracker: InnovationTracker,
                          rng: random.Random) -> bool:
    """Add one new enabled connection between a random valid pair, with a
    random weight in [-WEIGHT_RANGE, WEIGHT_RANGE].

    Valid pair (in_node, out_node):
      - out_node is not an input or bias node
      - in_node is not an output node
      - the pair is not already connected 
      - What is 1 more condition for an enabling a condition between 2 nodes? (think.) (answer provided in minimal-hints.md)

    Return True if a connection was added, False if no valid pair exists.

    Careful: a genome can contain the SAME (in, out) pair more than once,
    under two different innovation numbers (two parents invented it in
    different generations). Your code must not crash on such a genome.
    
    Innov Dictionary just safeguards against diff IN (for same connection) in the same generation.
    Across generations , there is no safeguard.
    (And its not much of  a big problem though. Why? )

    """
    # ===== YOUR CODE HERE =====
    valid_pairs = []
    existing_pairs = {
        (conn.in_node, conn.out_node)
        for conn in genome.connections.values()
    }
    for in_node in genome.nodes:
        for out_node in genome.nodes:
            if genome.nodes[out_node].type in ("input", "bias"):
                continue
            if genome.nodes[in_node].type == "output":
                continue
            if (in_node, out_node) in existing_pairs:
                continue
            if genome.would_create_cycle(in_node, out_node):
                continue
            valid_pairs.append((in_node, out_node))
    if not valid_pairs:
        return False
    in_node, out_node = rng.choice(valid_pairs)
    innovation = tracker.get_connection_innovation(in_node, out_node)
    genome.connections[innovation] = ConnectionGene(
        in_node,
        out_node,
        rng.uniform(-WEIGHT_RANGE, WEIGHT_RANGE),
        True,
        innovation
    )
    return True
    # ==========================




def mutate_add_node(genome: Genome, tracker: InnovationTracker,
                    rng: random.Random) -> bool:
    """Split a random enabled connection in_node -> out_node:
    disable it, add a hidden node, add in_node -> new (weight 1.0) and
    new -> out_node (old weight).
    But we will require ids right? Where will we get the ids from? (think.) (answer provided in minimal-hints.md)
    
    Return False if there is no enabled connection."""
    # ===== YOUR CODE HERE =====
    enabled_connections = [
        conn for conn in genome.connections.values()
        if conn.enabled
    ]
    if not enabled_connections:
        return False
    conn = rng.choice(enabled_connections)
    conn.enabled = False
    new_node_id, innov1, innov2 = tracker.get_split(
        conn.innovation,
        conn.in_node,
        conn.out_node
    )
    genome.nodes[new_node_id] = NodeGene(new_node_id, "hidden")
    genome.connections[innov1] = ConnectionGene(
        conn.in_node,
        new_node_id,
        1.0,
        True,
        innov1
    )
    genome.connections[innov2] = ConnectionGene(
        new_node_id,
        conn.out_node,
        conn.weight,
        True,
        innov2
    )
    return True
    # ==========================


def mutate_enable_disable(genome: Genome, rng: random.Random,
                          enable: bool) -> bool:
    """enable=True: enable a random disabled connection (
        But can we enable every connection? Are enabling some connections invalid?
        Which connections to skip? (think.) (answer provided in minimal-hints.md)
     enable=False: disable a random enabled connection.
    Return False if there is nothing to change."""
    # ===== YOUR CODE HERE =====
    if enable:
        candidates = [
            conn for conn in genome.connections.values()
            if not conn.enabled
            and not genome.would_create_cycle(conn.in_node, conn.out_node)
        ]
    else:
        candidates = [
            conn for conn in genome.connections.values()
            if conn.enabled
        ]
    if not candidates:
        return False
    conn = rng.choice(candidates)
    conn.enabled = enable
    return True  
    # ==========================
