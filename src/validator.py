from state_machine import ProtocolStateMachine

def validate_flow(expected, observed):
    sm = ProtocolStateMachine(expected)
    return sm.validate(observed)
