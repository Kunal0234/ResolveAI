from src.config import RETRIEVAL_THRESHOLD


def needs_escalation(best_distance):
    if best_distance is None:
        return True

    return best_distance > RETRIEVAL_THRESHOLD