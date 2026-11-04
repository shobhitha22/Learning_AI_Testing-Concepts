import json
import os

# Create a mock folder
folder_name = "playwright_reports"
os.makedirs(folder_name, exist_ok=True)

# Generate 100 base test cases
base_tests = []
for i in range(1, 101):
    base_tests.append({
        "id": f"TEST-{i.to_bytes((i.bit_length() + 7) // 8, 'big').hex() if i > 0 else '00'}",
        "title": f"Verify user authentication flow scenario {i}",
        "status": "expected"  # Playwright uses 'expected' for a normal pass
    })

# Define Run 1 (97 Pass, 3 Fail)
run1_tests = [dict(t) for t in base_tests]
run1_tests[14]["status"] = "unexpected" # TEST-15 fails
run1_tests[41]["status"] = "unexpected" # TEST-42 fails
run1_tests[87]["status"] = "unexpected" # TEST-88 fails

result1 = {"suites": [{"specs": run1_tests}]}

# Define Run 2 (97 Pass, 2 Fail, 1 Rerun Pass -> Flaky change!)
run2_tests = [dict(t) for t in base_tests]
run2_tests[14]["status"] = "expected"   # TEST-15 flipped: Fail -> Pass (Flaky!)
run2_tests[41]["status"] = "unexpected" # TEST-42 stayed: Fail -> Fail (True Failure)
run2_tests[65]["status"] = "unexpected" # TEST-66 flipped: Pass -> Fail (Flaky!)
run2_tests[87]["status"] = "unexpected" # TEST-88 stayed: Fail -> Fail (True Failure)

result2 = {"suites": [{"specs": run2_tests}]}

# Write files to folder
with open(os.path.join(folder_name, "result1.json"), "w") as f:
    json.dump(result1, f, indent=2)

with open(os.path.join(folder_name, "result2.json"), "w") as f:
    json.dump(result2, f, indent=2)

print(f"Research files created successfully inside standard directory: '{folder_name}'")
