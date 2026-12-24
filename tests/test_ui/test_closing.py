from unittest.mock import patch
from dooit.ui.tui import Dooit
from tests.test_ui.ui_base import run_pilot


async def closed_app() -> Dooit:
    async with run_pilot() as pilot:
        await pilot.pause()
        app = pilot.app
        assert isinstance(app, Dooit)

    assert not app.screen_stack
    return app


async def test_bar_timer_while_closing():
    app = await closed_app()

    def clock(_):
        return "12:00"

    app.api.plugin_manager._update_dooit_value(clock)


async def test_database_check_while_closing():
    app = await closed_app()

    with patch("dooit.ui.tui.manager.has_changed", return_value=True):
        await app.poll_dooit_db()
