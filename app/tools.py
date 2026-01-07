def get_branch_status(branch_id: str):
    # mock data
    return {
        "branch_id": branch_id,
        "online": False,
        "latency_ms": None,
        "note": "Mock: branch is offline"
    }

def create_incident(branch_id: str, severity: str):
    return {
        "ticket_id": "INC-1001",
        "branch_id": branch_id,
        "severity": severity,
        "status": "CREATED"
    }
