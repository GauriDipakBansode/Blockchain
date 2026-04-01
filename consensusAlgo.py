import threading
import time
import random

# Node states
FOLLOWER = "Follower"
CANDIDATE = "Candidate"
LEADER = "Leader"

# Global variables
leader_elected = False
lock = threading.Lock()


class Node(threading.Thread):
    def __init__(self, node_id, nodes):
        super().__init__()
        self.node_id = node_id
        self.nodes = nodes
        self.state = FOLLOWER
        self.votes = 0

    def run(self):
        global leader_elected
        
        # Random delay to simulate network
        time.sleep(random.uniform(1, 3))

        # Start election only if no leader yet
        if not leader_elected:
            self.start_election()

    def start_election(self):
        global leader_elected

        with lock:
            # If leader already chosen, stop
            if leader_elected:
                return

            self.state = CANDIDATE
            self.votes = 1  # vote for itself

            print(f"Node {self.node_id} started election")

            # Request votes from other nodes
            for node in self.nodes:
                if node.node_id != self.node_id:
                    if node.give_vote():
                        self.votes += 1

            # Check majority
            if self.votes > len(self.nodes) // 2:
                leader_elected = True
                self.become_leader()
            else:
                print(f"Node {self.node_id} failed to become leader")

    def give_vote(self):
        # Random vote simulation
        vote = random.choice([True, False])
        if vote:
            print(f"Node {self.node_id} gives vote")
        return vote

    def become_leader(self):
        self.state = LEADER
        print(f"\n🎉 Node {self.node_id} becomes LEADER\n")
        self.send_heartbeat()

    def send_heartbeat(self):
        for node in self.nodes:
            if node.node_id != self.node_id:
                print(f"Leader {self.node_id} sends heartbeat to Node {node.node_id}")


# Create nodes
num_nodes = 5
nodes = []

for i in range(num_nodes):
    node = Node(i + 1, nodes)
    nodes.append(node)

# Start all nodes
for node in nodes:
    node.start()

# Wait for all to finish
for node in nodes:
    node.join()