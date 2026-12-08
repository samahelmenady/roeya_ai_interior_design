"""Isolated pre-flight check for Cloudflare Workers AI models and remaining daily Neurons."""

from __future__ import annotations

import datetime
import json
import os
import sys
import requests

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.core.config import get_cloudflare_raw_config


def main() -> None:
    account_id, api_token, default_model = get_cloudflare_raw_config()
    headers = {"Authorization": f"Bearer {api_token}"}

    print(f"Configured default model: {default_model}")

    # 1. Check model availability
    models_url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/models/search?search=flux-2"
    r_models = requests.get(models_url, headers=headers, timeout=20)
    print(f"Models search HTTP status: {r_models.status_code}")
    if r_models.ok:
        results = r_models.json().get("result") or []
        for m in results:
            name = m.get("name")
            task = (m.get("task") or {}).get("name")
            print(f"  - {name} | task={task}")
    else:
        print("Models search error:", r_models.text[:300])

    # 2. Check today's (UTC) Neurons usage via GraphQL Analytics API (if token has Analytics Read)
    today_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    query = """
    query($accountTag: string!, $dateGeq: Date!) {
      viewer {
        accounts(filter: {accountTag: $accountTag}) {
          workersAiAdaptiveGroups(limit: 20, filter: {date_geq: $dateGeq}) {
            sum {
              neurons
            }
            dimensions {
              model
            }
          }
        }
      }
    }
    """
    r_gql = requests.post(
        "https://api.cloudflare.com/client/v4/graphql",
        headers={**headers, "Content-Type": "application/json"},
        json={"query": query, "variables": {"accountTag": account_id, "dateGeq": today_utc}},
        timeout=20,
    )
    print(f"GraphQL usage HTTP status: {r_gql.status_code}")
    try:
        gql_data = r_gql.json()
        print("GraphQL response:", json.dumps(gql_data, indent=2)[:800])
    except Exception:
        print("GraphQL raw:", r_gql.text[:400])


if __name__ == "__main__":
    main()
