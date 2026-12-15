import os

from openai import OpenAI

INCIDENT = {
    "id": 1042,
    "severity": "High",
    "category": "Ransomware",
    "status": "Open",
    "description": "A finance workstation was encrypted and a Bitcoin payment demand was displayed.",
}

CYBER_SYSTEM_PROMPT = (
    "You are an incident response analyst. Identify the attack type, give immediate "
    "containment actions as bullet points, then long-term prevention measures, then a risk "
    "assessment of Low / Medium / High / Critical. Priorities: protect data first, then "
    "restore service, then preserve evidence."
)


def build_incident_prompt(incident):
    return (
        f"Incident {incident['id']}\n"
        f"Severity: {incident['severity']}\n"
        f"Category: {incident['category']}\n"
        f"Status: {incident['status']}\n"
        f"Description: {incident['description']}\n\n"
        "Provide:\n"
        "1. Root cause analysis\n"
        "2. Immediate containment actions (bullet points)\n"
        "3. Long-term prevention measures\n"
        "4. Risk assessment (Low / Medium / High / Critical)"
    )


if __name__ == "__main__":
    prompt = build_incident_prompt(INCIDENT)
    print(prompt)
    print()

    api_key = os.environ.get("AI_API_KEY")
    if not api_key:
        raise SystemExit("AI_API_KEY not set - set it in your shell to send this prompt.")
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": CYBER_SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    print(response.choices[0].message.content)
