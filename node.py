import numpy as np
import random
from . import edge
import time


# 2) cmd: “python3 -m venv venv” , 3) “source venv/bin/activate” cmd: “ pip install -r requirements.txt “
class Node:
    def __init__(self, node_id, xyz, refractory_period, activation_threshold):
        self.node_id              = node_id
        self.xyz                  = xyz
        self.refractory_period    = refractory_period
        self.remaining_refractory = 0
        self.activation_threshold = activation_threshold
        self.weight_summation     = 0
        self.in_neighbors         = []
        self.out_neighbors        = []
        self.incident_edges       = []
        self.activation_times     = []
        self.activators           = [] # Elements are the Causal Path Tree nodes.


    def activate(self, activation_tag):
        print(f'  Node {self.node_id} fires!')
        # Record activation time.
        self.activation_times.append(activation_tag.activation_time)
        # Send a signal to each out neighbor.
        for edge in self.incident_edges:
            #print('edge: ', (edge.source.node_id, edge.target.node_id))
            edge.propagate_new_signal()
            #print(' signal tags (pre-)', [(tag.node_id,tag.activation_time) for tag in edge.signal_tags])
            edge.tag_signal(activation_tag)
            #print(' signal tags (post-)', [(tag.node_id,tag.activation_time) for tag in edge.signal_tags])
            #time.sleep(8)

    def reset(self):
        # Reset the weight summation to zero.
        self.weight_summation = 0
        # Set to refractory state.
        self.remaining_refractory = self.refractory_period
        # Reset the activators.
        self.activators = []

    def remember_signal_source(self, signal_source):
        self.activators.append(signal_source)

    def update_remaining_refractory(self, time_amount):
        assert self.remaining_refractory > 0
        self.remaining_refractory -= time_amount
        # Can't have negative time.
        if self.remaining_refractory <= 0:
            self.remaining_refractory = 0

    def add_weight_to_summation(self, weight):
        self.weight_summation += weight


    def __str__(self):
        return f"node: {self.node_id} \nactivators: {[aa.node_id for aa in self.activators]}"








