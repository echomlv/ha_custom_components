"""Demo Integration for testing event.

注册一个服务 demo_event.fire_now, 调用它时会触发名为 demo_event_triggered 的事件
"""

import logging

from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers.typing import ConfigType

# 定义domain和事件名称
DOMAIN = "demo_event"
MY_EVENT_NAME = "demo_event_triggered"


_LOGGER = logging.getLogger(__name__)


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Integration Init."""

    # 定义服务的回调函数
    async def handle_fire_service(call: ServiceCall):
        # 1.获取服务调用时传递的参数(例如： text)
        input_text = call.data.get("text", "Default Message")
        _LOGGER.info("Service called ! Firing event with text: %s", input_text)

        # 2. 准备事件数据
        event_data = {
            "source": "demo_event_integration",
            "message": input_text,
            "status": "success",
        }

        # 3.触发事件, 这将会把事件广播到HA的event总线
        hass.bus.async_fire(MY_EVENT_NAME, event_data)

    # 注册服务
    hass.services.async_register(DOMAIN, "fire_now", handle_fire_service)

    return True
