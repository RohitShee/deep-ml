def calculate_parameters(layers: list[dict]) -> int:
    """
    Calculate the total number of trainable parameters in a neural network.

    Args:
        layers: List of dictionaries, each describing a layer.

    Returns:
        Total number of trainable parameters (int).
    """
    param = 0
    for layer in layers :
        if layer['type']== 'dense' :
            param += layer['input_size']*layer['output_size']
            if 'bias' not in layer or layer['bias'] :
                param+=layer['output_size']
        if layer['type']== 'conv2d' :
            param += layer['in_channels']*layer['out_channels']*layer['kernel_size']*layer['kernel_size']
            if 'bias' not in layer or layer['bias']  :
                param+=layer['out_channels']
    return param
