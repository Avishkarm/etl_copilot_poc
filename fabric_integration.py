import msal
import os

FABRIC_SCOPE = ["https://api.fabric.microsoft.com/.default"]
FABRIC_BASE_URL = "https://api.fabric.microsoft.com"

TENANT_ID = os.getenv("AZURE_TENANT_ID")
CLIENT_ID = os.getenv("AZURE_CLIENT_ID")
CLIENT_SECRET = os.getenv("AZURE_CLIENT_SECRET")
WORKSPACE_ID = os.getenv("FABRIC_WORKSPACE_ID")


def get_fabric_access_token():
    app = msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=f"https://login.microsoftonline.com/{TENANT_ID}",
        client_credential=CLIENT_SECRET
    )

    token_response = app.acquire_token_for_client(scopes=FABRIC_SCOPE)

    if "access_token" not in token_response:
        raise Exception(f"Auth failed: {token_response}")

    return token_response["access_token"]


def create_fabric_pipeline(pipeline_payload: dict):
    token = get_fabric_access_token()

    url = f"{FABRIC_BASE_URL}/v1/workspaces/{WORKSPACE_ID}/pipelines"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(url, headers=headers, json=pipeline_payload)

    if response.status_code not in (200, 201):
        raise Exception(
            f"Fabric API failed: {response.status_code} {response.text}"
        )

    return response.json()
