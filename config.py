from dataclasses import dataclass

@dataclass
class Paths:
    data: str
    output: str

@dataclass
class NodeParams:
    activation_threshold: float

@dataclass
class EdgeParams:
    signal_weight: float

@dataclass
class NetworkParams:
    number_of_nodes: int
    number_of_edges: int
    number_of_time_steps: int

@dataclass
class Params:
    network: NetworkParams
    node: NodeParams
    edge: EdgeParams

@dataclass
class SNNConfig:
    paths: Paths
    params: Params