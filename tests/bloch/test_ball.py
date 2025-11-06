import numpy as np
from bloch.ball import BlochState

def test_createFromData():
        data = np.array([[ 0,   1],
                   [ 1,   0]])
        state = BlochState(data)
        np.testing.assert_equal(state.density, data)

def test_createFromVector():
        zUpDensity = np.array([[ 1,   0],
                   [ 0,   0]])
        zUpVec = np.array([1,  0])
        state = BlochState.fromVector(zUpVec)
        np.testing.assert_equal(state.density, zUpDensity)

        xUpDensity = np.array([[ 0.5,   0.5],
                   [ 0.5,   0.5]])
        xUpVec = np.array([1,  1])
        state = BlochState.fromVector(xUpVec)
        np.testing.assert_equal(state.density, xUpDensity)

        xDownDensity = np.array([[ 0.5,   -0.5],
                   [ -0.5,   0.5]])
        xDownVec = np.array([1,  -1])
        state = BlochState.fromVector(xDownVec)
        np.testing.assert_equal(state.density, xDownDensity)
