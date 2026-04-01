import simpy
import random

FOLLOWER = "Follower"
CANDIDATE = "Candidate"
LEADER = "Leader"

leader_elected = False


class Node:
    def __init__(self, env, node_id, nodes):
        self.env = env
        self.node_id = node_id
        self.nodes = nodes
        self.state = FOLLOWER
        self.votes = 0

    def run(self):
        global leader_elected

        # Simulate delay
        yield self.env.timeout(random.randint(1, 3))

        if not leader_elected:
            yield self.env.process(self.start_election())

    def start_election(self):
        global leader_elected

        if leader_elected:
            return

        self.state = CANDIDATE
        self.votes = 1

        print(f"[Time {self.env.now}] Node {self.node_id} started election")

        # Voting process
        for node in self.nodes:
            if node.node_id != self.node_id:
                vote = random.choice([True, False])
                if vote:
                    print(f"[Time {self.env.now}] Node {node.node_id} voted")
                    self.votes += 1

        # Majority check
        if self.votes > len(self.nodes) // 2:
            leader_elected = True
            self.state = LEADER

            print(f"\n🎉 [Time {self.env.now}] Node {self.node_id} is LEADER\n")

            yield self.env.process(self.heartbeat())
        else:
            print(f"[Time {self.env.now}] Node {self.node_id} failed")

    def heartbeat(self):
        for node in self.nodes:
            if node.node_id != self.node_id:
                print(f"[Time {self.env.now}] Leader {self.node_id} → Node {node.node_id}")
                yield self.env.timeout(1)


# Create simulation environment
env = simpy.Environment()

# Create nodes
nodes = []
num_nodes = 5

for i in range(num_nodes):
    node = Node(env, i + 1, nodes)
    nodes.append(node)

# Start all nodes
for node in nodes:
    env.process(node.run())

# Run simulation
env.run()