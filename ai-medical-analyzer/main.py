# import re

# REFERENCE_RANGES = {
#     "Glucose": (70, 140),
#     "Hemoglobin": (12, 16),
#     "Cholesterol": (0, 200)
# }

# def extract_tests(report_text):
#     pattern = r"([A-Za-z ]+):\s*([\d\.]+)"
#     tests = re.findall(pattern, report_text)
#     test_dict = {name.strip(): float(value) for name, value in tests}

#     print("Extracted Tests:", test_dict)  # 

#     return test_dict

# def analyze_tests(test_dict):
#     analysis = {}
#     for test, value in test_dict.items():
#         low, high = REFERENCE_RANGES.get(test, (0, 999))
#         if value < low:
#             status = "Low"
#         elif value > high:
#             status = "High"
#         else:
#             status = "Normal"
#         analysis[test] = {"value": value, "status": status}
#     return analysis


# report = """
# Glucose: 180
# Hemoglobin: 13.5
# Cholesterol: 250
# """

# tests = extract_tests(report)
# result = analyze_tests(tests)

# print(result)
