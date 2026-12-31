"""Handwritten digits on a larger canvas with room to move."""

import numpy as np
from scipy.ndimage import zoom
from sklearn.datasets import load_digits

DIGIT = 16       # the 8 by 8 digits are drawn twice as large
SIZE = 24        # and sit in the middle of a 24 by 24 picture


def digits():
    """Pictures from 0 to 1 and the number each one shows. They come with scikit-learn."""
    data = load_digits()
    edge = (SIZE - DIGIT) // 2
    larger = zoom(data.images / 16, (1, 2, 2), order=1)
    return np.pad(larger, ((0, 0), (edge, edge), (edge, edge))).astype("float32"), data.target


def move_right(pictures, pixels):
    """Nothing wraps round: the left fills with empty columns."""
    if pixels == 0:
        return pictures.copy()
    moved = np.zeros_like(pictures)
    moved[..., pixels:] = pictures[..., :-pixels]
    return moved
