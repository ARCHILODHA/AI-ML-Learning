import numpy as np

def residual_connection(input_data, transformed_data):
    """
    Add original input to transformed output.
    """

    if input_data.shape != transformed_data.shape:
        raise ValueError("Input shapes must be identical.")

    output = input_data + transformed_data

    return output


if __name__ == "__main__":
    input_data = np.array([
        [1, 2, 3],
        [4, 5, 6]
    ])

    transformed_data = np.array([
        [0.5, 0.5, 0.5],
        [1, 1, 1]
    ])

    output = residual_connection(
        input_data,
        transformed_data
    )

    print("Residual Connection Output:")
    print(output)
