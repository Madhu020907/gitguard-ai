
print("================================")
print("          GITGUARD AI")
print("================================")

print("Enter your code.")
print("Type END when finished.\n")

code_lines = []

while True:
    line = input()

    if line == "END":
        break

    code_lines.append(line)


def scan_code(code_lines):

    findings = []

    for line_number, line in enumerate(code_lines, start=1):

        lower_line = line.lower()

        if "eval(" in lower_line:
            findings.append({
                "issue": "Unsafe eval()",
                "severity": "HIGH",
                "line": line_number
            })

        if "exec(" in lower_line:
            findings.append({
                "issue": "Unsafe exec()",
                "severity": "HIGH",
                "line": line_number
            })

        if "password =" in lower_line or "password=" in lower_line:
            findings.append({
                "issue": "Possible hardcoded password",
                "severity": "HIGH",
                "line": line_number
            })

    return findings


results = scan_code(code_lines)

print("\n========== REVIEW REPORT ==========")

if len(results) == 0:
    print("No suspicious patterns detected.")

else:
    for finding in results:

        print("\nIssue:", finding["issue"])
        print("Severity:", finding["severity"])
        print("Line:", finding["line"])

print("\n========== REVIEW COMPLETE ==========")
