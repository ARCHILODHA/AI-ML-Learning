def learning_rate_warmup(
    step,
    warmup_steps,
    maximum_learning_rate
):
    """
    Gradually increase learning rate during warmup.
    """

    if warmup_steps <= 0:
        raise ValueError("Warmup steps must be positive.")

    if step < 0:
        raise ValueError("Step cannot be negative.")

    if step >= warmup_steps:
        return maximum_learning_rate

    learning_rate = (
        maximum_learning_rate * step / warmup_steps
    )

    return learning_rate


if __name__ == "__main__":

    warmup_steps = 10
    maximum_lr = 0.001

    for step in range(15):

        lr = learning_rate_warmup(
            step,
            warmup_steps,
            maximum_lr
        )

        print(
            f"Step {step}: Learning Rate = {lr:.6f}"
        )
