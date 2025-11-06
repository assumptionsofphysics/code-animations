import numpy as np

# State (density matrices)
#   - get matrix
#   - get coordinates
#   - get entropy
# Vector

class BlochState():
    def __init__(self: BlochState, data: np.ndarray):
        self.density = data
        
    @classmethod
    def fromVector(cls, vec: np.ndarray):
        diad = np.matmul(vec.reshape((2, 1)), vec.reshape((1, 2)).conjugate())
        return BlochState(diad / np.trace(diad))    
