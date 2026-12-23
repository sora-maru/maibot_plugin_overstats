import time

import pytest

from test_overstats import command, texts
from maibot_plugin_overstats.commands import parse
from maibot_plugin_overstats.state import StateStore


@pytest.mark.asyncio
async def test_strict_bare_matching_and_syntax_passthrough(setup):
    plugin, calls, sends = setup
    for value in ("今日总结123", "今日吃饭", "绑定Hero#123"):
        result = await command(plugin, value)
        assert result[2] == 0
    for value in ("今日 吃什么", "数据 不对", "单局 怎么打"):
        result = await command(plugin, value)
        assert result[2] == 0
    explicit = await command(plugin, "/今日 吃什么")
    assert explicit[2] == 2
    assert any("❌" in value for value in texts(sends))
    valid = await command(plugin, "今日总结")
    assert valid[2] == 2
    assert any("绑定" in value for value in texts(sends))


def test_wiki_alias_accepts_apostrophe_and_unclosed_quote():
    for alias in ("ow百科", "英雄百科", "ow英雄百科", "百科"):
        cmd, args = parse(f"{alias} 士兵76 what's up")
        assert cmd == "ow百科"
        assert args[-1] == "up"


@pytest.mark.asyncio
async def test_webui_state_operations_and_filter(setup):
    plugin, calls, sends = setup
    await plugin.store.put("bindings", "qq:1", "Hero#123")
    await plugin.store.put("cooldowns", "qq:1:是区吗", time.time() + 100)
    await plugin.store.put("review_usage", "qq:1", {"period": plugin._day(), "count": 2})
    summary = await plugin.webui_summary()
    assert summary["enabled"] == "已启用"
    assert isinstance(summary["pools"], str)
    users = await plugin.webui_users("Hero")
    assert users["users"][0]["player"] == "Hero#123"
    await plugin.webui_set_maintenance("维护中")
    assert (await plugin.webui_summary())["maintenance"] == "维护中"
    await plugin.webui_close_maintenance()
    await plugin.webui_reset_cooldown("qq:1")
    await plugin.webui_reset_review("qq:1")
    assert "qq:1:是区吗" not in plugin.store.data["cooldowns"]
    assert "qq:1" not in plugin.store.data["review_usage"]


@pytest.mark.asyncio
async def test_multi_node_health_reports_roles(setup):
    plugin, calls, sends = setup
    result = await plugin.webui_health()
    assert result["nodes"] and result["nodes"][0]["roles"] == "主地址"


@pytest.mark.asyncio
async def test_state_prunes_expired_records(tmp_path):
    store = StateStore(tmp_path)
    store.path.write_text('{"cooldowns":{"old":0,"new":9999999999},"review_usage":{"old":{"period":"2000-01-01","count":1},"new":{"period":"2099-01-01","count":1}}}', encoding="utf-8")
    await store.load()
    assert "old" not in store.data["cooldowns"]
    assert "old" not in store.data["review_usage"]
    await store.put("cooldowns", "expired", 0)
    assert "expired" not in store.data["cooldowns"]
