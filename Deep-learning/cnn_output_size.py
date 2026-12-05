def calculate_output_size(
    input_size,
    kernel_size,
    stride=1,
    padding=0
):
    """
    Calculate CNN output dimensions.
    """

    output_size = (
        input_size - kernel_size + 2 * padding
    ) // stride + 1

    return output_size


if __name__ == "__main__":

    height = 32
    width = 32

    kernel_size = 3
    stride = 1
    padding = 1

    output_height = calculate_output_size(
        height, kernel_size, stride, padding
    )

    output_width = calculate_output_size(
        width, kernel_size, stride, padding
    )

    print("Input Shape:", (height, width))

    print(
        "Output Shape:",
        (output_height, output_width)
    )
