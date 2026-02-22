import numpy as np

def calculate(list_numbers):
    if len(list_numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    arr = np.array(list_numbers).reshape(3, 3)

    def to_list(x):
        return x.tolist() if hasattr(x, "tolist") else x

    calculations = {
        'mean': [
            to_list(np.mean(arr, axis=0)),
            to_list(np.mean(arr, axis=1)),
            float(np.mean(arr))
        ],
        'variance': [
            to_list(np.var(arr, axis=0)),
            to_list(np.var(arr, axis=1)),
            float(np.var(arr))
        ],
        'standard deviation': [
            to_list(np.std(arr, axis=0)),
            to_list(np.std(arr, axis=1)),
            float(np.std(arr))
        ],
        'max': [
            to_list(np.max(arr, axis=0)),
            to_list(np.max(arr, axis=1)),
            int(np.max(arr))
        ],
        'min': [
            to_list(np.min(arr, axis=0)),
            to_list(np.min(arr, axis=1)),
            int(np.min(arr))
        ],
        'sum': [
            to_list(np.sum(arr, axis=0)),
            to_list(np.sum(arr, axis=1)),
            int(np.sum(arr))
        ]
    }

    return calculations
