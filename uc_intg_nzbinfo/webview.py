"""
NZB Info web view entities (opt-in).

:copyright: (c) 2025 by Meir Miyara.
:license: MPL-2.0, see LICENSE for more details.
"""

from ucapi import webview
from ucapi_framework import WebViewEntity

from uc_intg_nzbinfo.config import APP_DISPLAY, NZBInfoConfig


def create_webviews(config: NZBInfoConfig, device) -> list:
    if not config.use_webview:
        return []
    entities = []
    for app_name in config.enabled_apps:
        url = config.get_app_url(app_name)
        if not url:
            continue
        display_name = APP_DISPLAY.get(app_name, {}).get("name", app_name.title())
        entities.append(
            WebViewEntity(
                f"webview.{config.identifier}.{app_name}",
                f"{display_name} Web UI",
                options={webview.Options.URL: url},
                icon="uc:globe",
            )
        )
    return entities
