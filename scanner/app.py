from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def assess_bucket(config):
    findings = []
    score = 100

    # Public access check
    if config.get("public_access") is True:
        findings.append({
            "category": "Public Access",
            "severity": "HIGH",
            "issue": "Bucket allows public access.",
            "recommendation": "Block public access unless it is explicitly required."
        })
        score -= 25
    else:
        findings.append({
            "category": "Public Access",
            "severity": "PASS",
            "issue": "Public access is blocked.",
            "recommendation": "No action required."
        })

    # Encryption check
    if config.get("encryption") is False:
        findings.append({
            "category": "Encryption",
            "severity": "HIGH",
            "issue": "Bucket encryption is disabled.",
            "recommendation": "Enable server-side encryption for stored objects."
        })
        score -= 20
    else:
        findings.append({
            "category": "Encryption",
            "severity": "PASS",
            "issue": "Encryption is enabled.",
            "recommendation": "No action required."
        })

    # Versioning check
    if config.get("versioning") is False:
        findings.append({
            "category": "Versioning",
            "severity": "MEDIUM",
            "issue": "Object versioning is disabled.",
            "recommendation": "Enable versioning to help recover deleted or overwritten objects."
        })
        score -= 15
    else:
        findings.append({
            "category": "Versioning",
            "severity": "PASS",
            "issue": "Object versioning is enabled.",
            "recommendation": "No action required."
        })

    # Logging check
    if config.get("logging") is False:
        findings.append({
            "category": "Logging",
            "severity": "MEDIUM",
            "issue": "Access logging is disabled.",
            "recommendation": "Enable access logging for security monitoring and auditing."
        })
        score -= 15
    else:
        findings.append({
            "category": "Logging",
            "severity": "PASS",
            "issue": "Access logging is enabled.",
            "recommendation": "No action required."
        })

        # Access control check
    if config.get("access_control") == "weak":
        findings.append({
            "category": "Access Control",
            "severity": "HIGH",
            "issue": "Weak bucket access controls detected.",
            "recommendation": "Apply least-privilege permissions and review bucket policies."
        })
        score -= 25
    else:
        findings.append({
            "category": "Access Control",
            "severity": "PASS",
            "issue": "Access controls appear appropriately configured.",
            "recommendation": "Continue reviewing permissions regularly."
        })

    # Misconfiguration summary
    high_issues = any(f["severity"] == "HIGH" for f in findings)
    medium_issues = any(f["severity"] == "MEDIUM" for f in findings)

    if high_issues:
        misconfig_severity = "HIGH"
        misconfig_issue = "Critical misconfigurations detected."
        misconfig_recommendation = "Address all HIGH-severity issues immediately."
    elif medium_issues:
        misconfig_severity = "MEDIUM"
        misconfig_issue = "Some misconfigurations detected."
        misconfig_recommendation = "Review and address the MEDIUM-severity issues."
    else:
        misconfig_severity = "PASS"
        misconfig_issue = "No significant misconfigurations detected."
        misconfig_recommendation = "Continue keeping your bucket securely configured."

    findings.append({
        "category": "Misconfiguration",
        "severity": misconfig_severity,
        "issue": misconfig_issue,
        "recommendation": misconfig_recommendation
    })

    score = max(score, 0)

    if score >= 80:
        risk = "LOW"
    elif score >= 60:
        risk = "MEDIUM"
    else:
        risk = "HIGH"


    score = max(score, 0)

    if score >= 80:
        risk = "LOW"
    elif score >= 60:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    return {
        "score": score,
        "risk": risk,
        "findings": findings
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    config = request.get_json()

    if not config:
        return jsonify({
            "error": "No configuration was provided."
        }), 400

    result = assess_bucket(config)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)