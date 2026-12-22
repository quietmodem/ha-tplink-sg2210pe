import voluptuous as vol
from homeassistant import config_entries
from homeassistant.const import CONF_HOST, CONF_PASSWORD, CONF_USERNAME

DOMAIN = "tplink_sg2210pe"

class SG2210PEConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            return self.async_create_entry(title="TL-SG2210PE 主控交换机", data=user_input)

        schema = vol.Schema({
            vol.Required(CONF_HOST, default="192.168.111.6"): str,
            vol.Required(CONF_USERNAME, default="admin"): str,
            vol.Required(CONF_PASSWORD, default=""): str,
        })
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)

    async def async_step_reconfigure(self, user_input=None):
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            if not user_input.get(CONF_PASSWORD):
                user_input[CONF_PASSWORD] = entry.data.get(CONF_PASSWORD, "")
            return self.async_update_reload_and_abort(
                entry, data_updates=user_input
            )

        schema = vol.Schema({
            vol.Required(CONF_HOST, default=entry.data.get(CONF_HOST, "192.168.111.6")): str,
            vol.Required(CONF_USERNAME, default=entry.data.get(CONF_USERNAME, "admin")): str,
            vol.Optional(CONF_PASSWORD, default=""): str,
        })
        return self.async_show_form(step_id="reconfigure", data_schema=schema)
