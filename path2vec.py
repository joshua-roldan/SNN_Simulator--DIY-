class CausalPathTreeNode():
    def __init__(self, node_id, activation_time):
        self.node_id = node_id
        self.activation_time = activation_time
        self.children = []
        self.parents  = []
        self.subgraphs = [] # will be used to store the subgraphs.

    def addChild(self, child):
        self.children.append(child)
    
    def addParent(self, parent):
        self.parents.append(parent)

    def addSubgraph(self, subgraph):
        self.subgraphs.append(subgraph)

    def __str__(self):
        return f"node: {self.node_id}, activation time: {self.activation_time}, \nparent: {[(parent.node_id, parent.activation_time) for parent in self.parents]}, \nchildren: {[(child.node_id, child.activation_time) for child in self.children]}"



"""
from collections import deque
import time

def breadth_first_traversal(queue, gen):

    print("gen: ", gen)
    while queue != deque([set()]):

      # From current generation, get the next gen.
      current_generation = queue[0]
      population_size =len(current_generation)
      # Create next generation.
      next_generation = []
      for parent in current_generation:
          next_generation.extend(parent.children)
      queue.append(set(next_generation)) # making it a set removes duplicates!

      # Extract whatever data from current generation.
      for p, parent in enumerate(current_generation):
          if p % (population_size/10) == 0:
            print("pop %", 100* (p/population_size), 'total', population_size, "node_id", parent.node_id, " act time", parent.activation_time)
      
      # Remove current gen, and move on to next gen.
      queue.popleft()
      gen += 1
      queue = breadth_first_traversal(queue, gen)


        
    return queue

      

Q = deque([[snn.root]])
Q = breadth_first_traversal(Q, gen = 0)

"""

"""
from collections import deque

# dynamic_path is our time-varying path cutter.

def depth_first_traversal(treeNode, direction, depth, dynamic_path, l_paths):
    
    # If we have gone deep enough, go back.
    if len(dynamic_path) == depth:
        print('depth reached')
        #print('gen: ', len(dynamic_path), 'dynamic path: ', dynamic_path)
        #print('treeNode id:  ', treeNode.node_id)
        dynamic_path.pop()

    # If we can go deeper, ...
    elif (len(dynamic_path) < depth):
        # Get the population size for the direct relatives.
        next_gen_population_size = len(get_next_generation(treeNode, direction))

        # if there isn't another generation, go back.
        if next_gen_population_size == 0:
            print('no more generations')
            print('gen: ', len(dynamic_path), 'dynamic path: ', dynamic_path)
            print('treeNode id:  ', treeNode.node_id)
            dynamic_path.pop()

        # and if there is another generation, go forward ...
        elif (len(dynamic_path) < depth) and (next_gen_population_size > 0):
            print('go deeper')
            next_generation = get_next_generation(treeNode, direction)
            # We have a 'fixed' dynamic_l_path form.
            # Loop through the members of the next generation.
            for member in next_generation:
                # We have branch from the 'fixed' dynamic_l_path form.
                dynamic_path.append(member.node_id)
                # Repeat for this new member.
                dynamic_path, l_paths = depth_first_traversal(member, direction, depth, dynamic_path, l_paths)

    return dynamic_path, l_paths

treeNode = ggg_child_0
direction = 'down'
depth = 2

treeNode = snn.root
direction = 'down'
depth = 2


dynamic_path = deque([])
l_paths = []
l_path, l_paths = depth_first_traversal(treeNode, direction, depth, dynamic_path, l_paths)

print(l_paths)


"""
