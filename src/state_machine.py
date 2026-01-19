class ProtocolStateMachine:
    def __init__(self, expected_flow):
        self.expected_flow = expected_flow

    def validate(self, observed_flow):
        errors = []
        exp_idx = 0

        for msg in observed_flow:
            if exp_idx < len(self.expected_flow) and msg == self.expected_flow[exp_idx]:
                exp_idx += 1
            else:
                errors.append(f"Unexpected or out-of-order message: {msg}")

        if exp_idx < len(self.expected_flow):
            missing = self.expected_flow[exp_idx:]
            errors.append(f"Missing messages: {missing}")

        return errors
