import random
import time

def simulate_call_flow(flow):
    simulated_log = []

    for msg in flow:
        simulated_log.append(msg)
        time.sleep(random.uniform(0.01, 0.05))

    return simulated_log
