"""The "hello world async" custom component.

This component implements the bare minimum that a component should implement.

Configuration:

To use the hello_world component you will need to add the following to your
configuration.yaml file.

hello_world_async:
"""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers.typing import ConfigType

DOMAIN = "hello_world_async"


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up a skeleton component."""
    hass.states.async_set("hello_world_async.state", "OK")

    # 如果这里有需要等待的操作，会使用 'await' 关键字
    # await asyncio.sleep(1)

    return True
