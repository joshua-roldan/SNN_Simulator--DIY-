from .snn import SpikingGraph
from .node import Node
from .edge import Edge
from .path2vec import CausalPathTreeNode
from .work_bench import plot_spike_train

import networkx as nx
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import random
import time
import copy



class Simulator:
    def __init__(self):
        self.snn = SpikingGraph({}, {})
        self.global_time = 0

    def create_crdm_network(self, number_of_nodes=10, number_of_edges=25):

        random.seed(100)

        node_set = {}
        edge_set = {}

        # Create the nodes.
        for ii in range(number_of_nodes):
            # Assign the node values.
            xyz                  = random.sample(range(1, 10), 3)
            refractory_period    = np.array(random.randrange(80, 100)) * (1/100)
            activation_threshold = 1

            node_set[ii] = Node(ii, xyz, refractory_period, activation_threshold)

        # Create the edges.
        for jj in range(number_of_edges):
            # Assign edge values.
            node_id1, node_id2 = random.sample(range(0, number_of_nodes), 2)
            source, target = node_set[node_id1], node_set[node_id2]
            signal_speed   = random.randrange(1000, 6000) * (1/10000)
            signal_weight  = 0.5

            edge_set[jj]   = Edge(source, target, signal_speed, signal_weight)
            edge_set[jj].assign_path_length()

        self.snn = SpikingGraph(node_set, edge_set)

    
    def simulate_network(self, nodes_to_stimulate= [0, 1, 2, 3, 4]):

        # Initialize the global time.
        print('global time: ', self.global_time)

        # Begin the dynamics.
        #snn.stimulus(node_to_stimulate = 0)
        self.snn.stimuli(nodes_to_stimulate)#, 5, 6, 7, 8, 9])

        # Continue the dynamics.
        number_of_time_steps = 1_000
        for time_step in range(number_of_time_steps):
            print('time_step: ', time_step)
            # Go through the edges and see what signal(s) arrive next.
            next_signal_arrival_time = self.snn.find_next_signal_arrival()
            # Move the snn (signals) forward in time based on this next arrival time.
            self.snn.move_forward_in_time(time_amount= next_signal_arrival_time)
            # Update the global time.
            self.global_time += next_signal_arrival_time
            print('global time: ', self.global_time)
            # Determine whether the signals have caused a node to activate.
            # If a node does activate, let it send new signals to its neighbors.
            self.snn.check_if_a_node_activates(self.global_time)


    def store_spiking_events(self):
        self.snn.store_spiking_events()

    def get_spike_frequency_vector(self):
        sfv = []
        for node, spks in enumerate(self.snn.spiking_events):
            sfv.append( len(spks) )
        sfv = np.array(sfv)
        return sfv

    def simulation_time_lapsed(self):
        print('simulated')
        print('simulation lapsed: ', self.global_time)


    def visualize_3D_embedded_graph(self):
        self.snn.visualize_graph(fig_int=0)


    def visualize_spike_train(self):
        print('Spiking Events:', self.snn.spiking_events)
        fig_int=1; plot_spike_train(fig_int, self.snn.spiking_events, self.snn.number_of_nodes)


class LoopSimulator():
    def __init__(self):
        self.spike_freq_list = []

    def create_root_sim(self, number_of_nodes=10, number_of_edges=25):
        # 'root simulator': Make the original version of the underlying snn and parameters which will process all input data.
        self.root_sim = Simulator()
        self.root_sim.create_crdm_network(number_of_nodes, number_of_edges)
        print('Created underlying network')

    def add_simulation(self, class_label = None, nodes_to_stimulate=[0, 1, 2, 3, 4] ):
        sim_copy = copy.deepcopy(self.root_sim)
        sim_copy.simulate_network(nodes_to_stimulate)
        sim_copy.simulation_time_lapsed()
        sim_copy.store_spiking_events()
        #sim_copy.visualize_spike_train()
        sfv = sim_copy.get_spike_frequency_vector()
        self.spike_freq_list.append(sfv)

    



    




