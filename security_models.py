
# --- BELL-LAPADULA CONFIDENTIALITY MODEL ---

CLEARANCE_LEVELS = {
    "UNCLASSIFIED": 1,
    "CONFIDENTIAL": 2,
    "SECRET": 3
}


class BellLaPadulaSystem:

    def __init__(self):
        self.documents = [
            {
                "id": "DOC01",
                "classification": "UNCLASSIFIED",
                "data": "Public website text."
            },
            {
                "id": "DOC02",
                "classification": "CONFIDENTIAL",
                "data": "Internal corporate roadmap."
            },
            {
                "id": "DOC03",
                "classification": "SECRET",
                "data": "Merger acquisition targets."
            }
        ]

    def read_document(self, user_clearance, doc_id):
        doc = next(
            (d for d in self.documents if d["id"] == doc_id),
            None
        )

        if not doc:
            return "Document not found."

        # No Read Up
        if CLEARANCE_LEVELS[user_clearance] < CLEARANCE_LEVELS[doc["classification"]]:
            return f"[BLP BLOCK] Access Denied: {user_clearance} cannot read {doc['classification']} content."

        return f"[BLP ALLOWED] Reading: {doc['data']}"

    def write_document(self, user_clearance, doc_id, new_data):
        doc = next(
            (d for d in self.documents if d["id"] == doc_id),
            None
        )

        if not doc:
            return "Document not found."

        # No Write Down
        if CLEARANCE_LEVELS[user_clearance] > CLEARANCE_LEVELS[doc["classification"]]:
            return f"[BLP BLOCK] Access Denied: {user_clearance} cannot write down to {doc['classification']}."

        return f"[BLP ALLOWED] Data written successfully to {doc_id}."


# --- CLARK-WILSON INTEGRITY MODEL ---

class ClarkWilsonLedger:

    def __init__(self):
        self.financial_ledger = {"balance": 1000.00}
        self.checksum = hash(1000.00)

    def integrity_verification_procedure(self):
        calculated_hash = hash(self.financial_ledger["balance"])

        if calculated_hash != self.checksum:
            return "[INTEGRITY CRISIS] Ledger has been altered directly outside a TP!"

        return "[INTEGRITY VALID] Ledger checksum verification successful."

    def transformation_procedure_deposit(self, user_role, amount):

        if user_role != "CERTIFIED_CLERK":
            return "[CW BLOCK] Unauthorized Entity: Only a CERTIFIED_CLERK can execute this TP."

        self.financial_ledger["balance"] += amount
        self.checksum = hash(self.financial_ledger["balance"])

        return f"[CW SUCCESS] Transformed ledger balance to: {self.financial_ledger['balance']}"
