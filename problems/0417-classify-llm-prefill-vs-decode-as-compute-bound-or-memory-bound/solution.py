def classify_llm_phases(num_params: int, sequence_length: int, batch_size: int,
                        bytes_per_param: int, peak_flops: float,
                        peak_bandwidth: float) -> dict:
    """
    Analyze prefill and decode phases of LLM inference using the Roofline Model.

    Simplifying assumptions: ~2 FLOPs per parameter per token (one multiply-add),
    and weights are read from memory once per forward pass (KV cache and
    activation traffic are ignored).
    """
    ridge_point = peak_flops / peak_bandwidth  # FLOP/byte

    def analyze(tokens_per_pass: int) -> dict:
        total_flops = 2 * num_params * tokens_per_pass
        memory_bytes = num_params * bytes_per_param
        arithmetic_intensity = total_flops / memory_bytes

        bottleneck = 'memory-bound' if arithmetic_intensity < ridge_point else 'compute-bound'
        achieved_flops = min(peak_flops, arithmetic_intensity * peak_bandwidth)
        utilization_percent = achieved_flops / peak_flops * 100

        return {
            'total_flops': total_flops,
            'memory_bytes': memory_bytes,
            'arithmetic_intensity': arithmetic_intensity,
            'bottleneck': bottleneck,
            'achieved_flops': achieved_flops,
            'utilization_percent': utilization_percent,
        }

    return {
        'ridge_point': ridge_point,
        'prefill': analyze(sequence_length),  # all prompt tokens in one pass
        'decode': analyze(batch_size),        # one token per sequence per step
    }