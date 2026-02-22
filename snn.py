import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
import time

from .path2vec import CausalPathTreeNode

class SpikingGraph(nx.DiGraph):
    def __init__(self, node_set, edge_set):
        super().__init__()
        # Define a dictionary whose integer key-values map to an Node object.
        self.node_set = node_set
        self.number_of_nodes = len(self.node_set.keys())
        # Define a dictionary whose integer key-values map to an Edge object.
        self.edge_set = edge_set
        self.number_of_edges = len(self.edge_set.keys())
        # Connect node to edge data.
        self.link_nodes_to_edges()
        # Initialize the causal path tree.
        self.create_causal_path_tree()
        # Initialize neural data aka spiking events.
        self.spiking_events = []
        

    def link_nodes_to_edges(self):
        # Link the nodes to edges as incident.
        for jj in self.edge_set.keys():
            edge = self.edge_set[jj]
            edge.source.incident_edges.append(edge)

    def create_causal_path_tree(self):
        # Initialize the causal path tree.
        self.root = CausalPathTreeNode(node_id='root', activation_time= -1)

    def stimulus(self, node_to_stimulate):
        # Add to the Causal Path Tree.
        node_activation = CausalPathTreeNode(node_id= self.node_set[node_to_stimulate].node_id, activation_time=0)
        self.root.addChild(node_activation)
        node_activation.addParent(self.root)
        # Specify the node to activate.
        self.node_set[node_to_stimulate].activate(node_activation)
        self.node_set[node_to_stimulate].reset()

    def stimuli(self, nodes_to_stimulate):
        for node in nodes_to_stimulate:
            self.stimulus(node)

    def find_next_signal_arrival(self):
        # Move time forward until the next signal arrival.
        next_signal_arrival_time = 1_000_000 # Start with an upperbound.
        # Loop through all the edges and determine the next signal arrival time.
        for jj in range(self.number_of_edges):
            edge = self.edge_set[jj]
            # Check if not empty.
            if len(edge.propagating_signals) != 0:
                arrival_time = edge.propagating_signals[0]
                if arrival_time < next_signal_arrival_time:
                    next_signal_arrival_time = arrival_time
        # We should get the next global signal arrival event.
        return next_signal_arrival_time

    def move_forward_in_time(self, time_amount):
        # Loop through all nodes and update remaining refractory time.
        for ii in self.node_set.keys():
            node = self.node_set[ii]
            # Check if node is refractory.
            if node.remaining_refractory > 0:
                node.update_remaining_refractory(time_amount)
        # Loop through all edges and update the signals' arrivals.
        for jj in self.edge_set.keys():
            edge = self.edge_set[jj]
            # Check that the signal set is not empty.
            if len(edge.propagating_signals) > 0:
                edge.move_signals_forward_in_time(time_amount)
                signal_arrives_at_target = edge.check_if_a_signal_arrives()
                if signal_arrives_at_target == True:
                    # From the tag, point to the tree node in the Causal Path Tree.
                    tag = edge.signal_tags.popleft()
                    # Forget the signal from the set of propagating signals.
                    signal = edge.propagating_signals.popleft()
                    # If target node is not refractory...
                    if edge.target.remaining_refractory == 0:
                        # Add signal weight to target node's summation (if node isn't refractory).
                        edge.target.add_weight_to_summation(edge.signal_weight)
                        # Transfer signal tag to target node.
                        edge.target.remember_signal_source(tag)
                    else:
                        print(f'  Node {edge.target.node_id} is refractory.')


    def check_if_a_node_activates(self, global_time):
        for ii in self.node_set.keys():
            node = self.node_set[ii]
            # If the sum of the weights pass the threshold, then the node activates.
            if node.weight_summation >= node.activation_threshold:
                # Tag activation to a tree node in the Causal Path Tree.
                activation_tag = CausalPathTreeNode(node_id= node.node_id, activation_time= global_time)
                # Link node activation to the parent Causal Path Tree nodes.
                for aa in node.activators:
                    aa.addChild(activation_tag)
                    activation_tag.addParent(aa)
                # Send the signals to its downstream nodes.
                node.activate(activation_tag)
                # Reset node (incl. refractory period)
                node.reset()


    def __str__(self):
        return f"number of nodes: {self.number_of_nodes}\nnode set: {self.node_set}\nnumber of edges: {self.number_of_edges} \nedge set: {self.edge_set}"


    def store_spiking_events(self):
        for ii in self.node_set.keys():
            node = self.node_set[ii]
            activation_times = node.activation_times
            self.spiking_events.append(activation_times)

    def visualize_graph(self, fig_int):
        number_of_nodes = len(self.node_set.items())
        number_of_edges = len(self.edge_set.items())

        # node corrd in 3D space.
        node_xyz = np.array([self.node_set[node_id].xyz for node_id in range(number_of_nodes)])
        # Random edge connections.
        edge_xyz = np.array([(self.edge_set[jj].source.node_id, self.edge_set[jj].target.node_id) for jj in range(number_of_edges)])


        # Create the 3D figure: https://networkx.org/documentation/stable/auto_examples/3d_drawing/plot_basic.html#sphx-glr-auto-examples-3d-drawing-plot-basic-py
        fig = plt.figure(num=fig_int)
        ax = fig.add_subplot(111, projection="3d")
        # Plot the nodes - alpha is scaled by "depth" automatically
        ax.scatter(*node_xyz.T, s=100, ec="w")
        # # Plot the edges
        for u,v in edge_xyz:
            vizedge = np.array([node_xyz[u], node_xyz[v]])
            ax.plot(*vizedge.T, color="blue")

        def _format_axes(ax):
            """Visualization options for the 3D axes."""
            # Turn gridlines off
            ax.grid(False)
            # Suppress tick labels
            for dim in (ax.xaxis, ax.yaxis, ax.zaxis):
                dim.set_ticks([])
            # Set axes labels
            ax.set_xlabel("x")
            ax.set_ylabel("y")
            ax.set_zlabel("z")

        _format_axes(ax)
        fig.tight_layout()
        plt.show(block=False)
                





