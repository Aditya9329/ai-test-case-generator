from app.generator import generate_test_case

requirement = input("Enter software requirement: ")

result = generate_test_case(requirement)

print("\nGenerated Test Cases:\n")

for test_case in result.test_cases:

    print(f"ID: {test_case.test_case_id}")
    print(f"Scenario: {test_case.scenario}")
    print(f"Priority: {test_case.priority}")
    print(f"Steps: {test_case.steps}")
    print(f"Expected Result: {test_case.expected_result}")
    print("-" * 50)