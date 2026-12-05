
from security_models import BellLaPadulaSystem, ClarkWilsonLedger

print("=========================================")
print(" PART A: TESTING BELL-LAPADULA MODEL")
print("=========================================")

blp = BellLaPadulaSystem()

# Test 1: Confidential user tries to read Secret
print(blp.read_document("CONFIDENTIAL", "DOC03"))

# Test 2: Secret user tries to write to Unclassified
print(blp.write_document(
    "SECRET",
    "DOC01",
    "Leaking corporate secret text!"
))

print("\n=========================================")
print(" PART B: TESTING CLARK-WILSON INTEGRITY")
print("=========================================")

cw = ClarkWilsonLedger()

# Verify initial baseline state
print(cw.integrity_verification_procedure())

# Malicious user modifies database directly
print("\n[ATTACK] Rogue user accesses dictionary directly and injects money...")

cw.financial_ledger["balance"] = 999999.00

# Run integrity verification
print(cw.integrity_verification_procedure())
