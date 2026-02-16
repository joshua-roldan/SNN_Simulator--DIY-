from snn import SpikingGraph
from node import Node
from edge import Edge
from path2vec import CausalPathTreeNode
from work_bench import plot_spike_train

import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import random
import time

#random.seed(10)

""" ------------------------------------------- """
"""       Create Geometric Network              """
""" ------------------------------------------- """

number_of_nodes = 10
number_of_edges = 25


""" ----- Create the 3D embedded nodes -------- """

node_set = {}
for ii in range(number_of_nodes):
    # Assign the node values.
    xyz                  = random.sample(range(1, 10), 3)
    refractory_period    = np.array(random.randrange(80, 100)) * (1/100)
    activation_threshold = 1

    node_set[ii] = Node(ii, xyz, refractory_period, activation_threshold)

""" ----- Create the geometric edges ---------- """

edge_set = {}
for jj in range(number_of_edges):
    # Assign edge values.
    node_id1, node_id2 = random.sample(range(0, number_of_nodes), 2)
    source, target = node_set[node_id1], node_set[node_id2]
    signal_speed   = random.randrange(1000, 6000) * (1/10000)
    signal_weight  = 0.5

    edge_set[jj]   = Edge(source, target, signal_speed, signal_weight)
    edge_set[jj].assign_path_length()


""" --- Create the spiking geometric network ---- """

snn = SpikingGraph(node_set, edge_set)

""" ------------------------------------------- """
"""            Simulate Network                 """
""" ------------------------------------------- """

global_time = 0; print('global time: ', global_time)

# Begin the dynamics.
#snn.stimulus(node_to_stimulate = 0)
nodes_to_stimulate= [0, 1, 2, 3, 4]
snn.stimuli(nodes_to_stimulate)#, 5, 6, 7, 8, 9])

# Continue the dynamics.
number_of_time_steps = 1_000
for time_step in range(number_of_time_steps):
    print('time_step: ', time_step)
    # Go through the edges and see what signal(s) arrive next.
    next_signal_arrival_time = snn.find_next_signal_arrival()
    # Move the snn (signals) forward in time based on this next arrival time.
    snn.move_forward_in_time(time_amount= next_signal_arrival_time)
    # Update the global time.
    global_time += next_signal_arrival_time
    print('global time: ', global_time)
    # Determine whether the signals have caused a node to activate.
    # If a node does activate, let it send new signals to its neighbors.
    snn.check_if_a_node_activates(global_time)


""" ------- Visualize the graph connectivity --- """
snn.visualize_graph(fig_int=0)


""" ------- Visualize the spike train ---------- """
neuralData = []
for ii in snn.node_set.keys():
    node = snn.node_set[ii]
    activation_times = node.activation_times
    neuralData.append(activation_times)
fig_int=1; plot_spike_train(fig_int, neuralData, snn.number_of_nodes)







