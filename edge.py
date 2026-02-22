from . import node
from collections import deque
import numpy as np

class Edge:
    def __init__(self, source, target, signal_speed, signal_weight):
        self.source        = source
        self.target        = target
        self.path_length   = 1_000_000
        self.signal_speed  = signal_speed
        self.signal_latency= None
        self.signal_weight = signal_weight
        self.propagating_signals = deque([])
        self.signal_tags   = deque([])
        self.update_node_neighborhoods()

    def update_node_neighborhoods(self):
        # Update the nodes so they know that they are connected to each other.
        if self.target not in self.source.out_neighbors:
           self.source.out_neighbors.append(self.target)
        if self.source not in self.target.in_neighbors:
           self.target.in_neighbors.append(self.source)

    def assign_path_length(self):
        # Inspired by distance = rate * time.
        #delta = 0.0001
        self.path_length  = self.signal_speed * self.target.refractory_period

    def assign_signal_latency(self):
        self.signal_latency = self.path_length / self.signal_speed

    def propagate_new_signal(self):
        time_stamp = self.path_length / self.signal_speed
        self.propagating_signals.append(time_stamp)

    def tag_signal(self, node_activation):
        self.signal_tags.append(node_activation)

    def move_signals_forward_in_time(self, time_amount):
        # Convert deque into a numpy array to utilize subtraction, then convert back.
        self.propagating_signals = deque( np.asarray(self.propagating_signals) - time_amount )

    def check_if_a_signal_arrives(self):
        # Check if a signal arrived at the target node. That is, timestamp = 0.
        signal_arrives = False
        if self.propagating_signals[0] == 0:
            signal_arrives = True
        return signal_arrives
