import numpy as np
import typing


def _safe_divide(numerator: np.ndarray, denominator: np.ndarray) -> np.ndarray:
    """Divide column-wise, columns with zero denominator become 0"""
    return np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator != 0)


class MinMaxScaler:
    def fit(self, data: np.ndarray) -> None:
        """Store calculated statistics

        Parameters:
        data: train set, size (num_obj, num_features)
        """
        data = np.asarray(data, dtype=np.float64)
        self.data_min = data.min(axis=0)
        self.data_range = np.ptp(data, axis=0)

    def transform(self, data: np.ndarray) -> np.ndarray:
        """
        Parameters:
        data: train set, size (num_obj, num_features)

        Return:
        scaled data, size (num_obj, num_features)
        """
        shifted = np.asarray(data, dtype=np.float64) - self.data_min
        return _safe_divide(shifted, np.broadcast_to(self.data_range, shifted.shape))


class StandardScaler:
    def fit(self, data: np.ndarray) -> None:
        """Store calculated statistics

        Parameters:
        data: train set, size (num_obj, num_features)
        """
        data = np.asarray(data, dtype=np.float64)
        self.mean = data.mean(axis=0)
        self.std = data.std(axis=0)

    def transform(self, data: np.ndarray) -> np.ndarray:
        """
        Parameters:
        data: train set, size (num_obj, num_features)

        Return:
        scaled data, size (num_obj, num_features)
        """
        centered = np.asarray(data, dtype=np.float64) - self.mean
        return _safe_divide(centered, np.broadcast_to(self.std, centered.shape))
