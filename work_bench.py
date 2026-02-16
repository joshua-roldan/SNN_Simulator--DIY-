from collections import deque

import numpy as np
import matplotlib.pyplot as plt

a = [[0,0,0]] * 3
print(a)

# Set the random seed for data generation
np.random.seed(2)
# Create rows of random data with 50 data points simulating rows of spike trains
neuralData = np.random.random([8, 50])
#print(neuralData)

def plot_spike_train(fig_int, neuralData, number_of_nodes):
    plt.figure(fig_int, figsize=(20, 8))
    # Set different colors for each neuron
    colorCodes = np.array([[0,0,0]] * number_of_nodes)

    # colorCodes = np.array([[0, 0, 0],
    #                         [0, 0, 0],
    #                         [0, 1, 0],
    #                         [0, 0, 1],
    #                         [1, 1, 0],
    #                         [1, 0, 1],
    #                         [0, 1, 1],
    #                         [1, 0, 1]])

                        
    # Set spike sizes for each neuron
    lineSize = [0.5] * number_of_nodes
    #lineSize = [0.4, 0.3, 0.2, 0.8, 0.5, 0.6, 0.7, 0.9]                                  

    # Draw a spike raster plot
    plt.eventplot(neuralData, color=colorCodes, linelengths = lineSize)     

    # Provide the title for the spike raster plot
    plt.title('Spike Raster Plot')

    # Give x axis label for the spike raster plt
    plt.xlabel('Spike Time')

    # Give y axis label for the spike raster plot
    plt.ylabel('Neuron')

    # Display the spike raster plot
    plt.show()
