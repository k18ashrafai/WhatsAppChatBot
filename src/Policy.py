from .models import Policy, PolicyResponse,PolicySelectionRequest

def get_policies() -> PolicyResponse:

    return PolicyResponse(
        policies=[
            Policy(
                id="JEEVAN_LABH",
                name="LIC Jeevan Labh"
            ),
            Policy(
                id="JEEVAN_UMANG",
                name="LIC New JEEVAN Umang"
            )
        ]
    )

