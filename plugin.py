from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

import discord

from pulse import PluginAPI

STATUS_LABELS = {
    discord.Status.online: "Online",
    discord.Status.idle: "Idle",
    discord.Status.dnd: "Do Not Disturb",
    discord.Status.offline: "Offline",
}


def setup(api: PluginAPI) -> None:
    """Register the /uptime command.

    This plugin is intentionally small and heavily readable so plugin authors can use it as a
    practical example of accessing the bot instance, computing values, and returning an embed.
    """

    @api.slash_command(
        name="uptime",
        description="Show Pulse uptime, status, connection platform, and ping.",
    )
    async def uptime(interaction: discord.Interaction) -> None:
        started_at = getattr(api.bot, "started_at", datetime.now(UTC))
        now = datetime.now(UTC)
        platform_text = describe_platform(interaction.guild.me if interaction.guild else None)
        embed = discord.Embed(
            title="Pulse Status",
            description="Runtime information provided by the example uptime plugin.",
            color=discord.Color.blurple(),
            timestamp=now,
        )
        embed.add_field(name="Uptime", value=format_duration(now - started_at), inline=False)
        embed.add_field(name="Status", value=describe_status(api.bot), inline=True)
        embed.add_field(name="Platform", value=platform_text, inline=True)
        embed.add_field(name="Ping", value=f"{round(api.bot.latency * 1000)} ms", inline=True)
        await interaction.response.send_message(embed=embed, ephemeral=False)


def format_duration(duration: timedelta) -> str:
    """Return a human-readable duration like '2 days, 3 hours, 4 minutes, 5 seconds'."""

    total_seconds = max(0, int(duration.total_seconds()))
    days, remainder = divmod(total_seconds, 86_400)
    hours, remainder = divmod(remainder, 3_600)
    minutes, seconds = divmod(remainder, 60)
    parts = [
        plural(days, "day"),
        plural(hours, "hour"),
        plural(minutes, "minute"),
        plural(seconds, "second"),
    ]
    return ", ".join(part for part in parts if not part.startswith("0 ")) or "0 seconds"


def plural(value: int, unit: str) -> str:
    return f"{value} {unit}" if value == 1 else f"{value} {unit}s"


def describe_status(bot: discord.Client) -> str:
    """Describe the bot's current Discord status."""

    return STATUS_LABELS.get(getattr(bot, "status", discord.Status.offline), "Unknown")


def describe_platform(member: Any | None) -> str:
    """Describe where Discord reports the bot as connected.

    Discord exposes desktop/web/mobile presence per guild member when presence data is available.
    Some bots or guilds may not expose this information, so the plugin reports Unknown instead of
    failing. That makes the plugin safe to copy into other projects.
    """

    if member is None:
        return "Unknown"

    platforms: list[str] = []
    status_attributes = (
        ("Desktop", "desktop_status"),
        ("Web", "web_status"),
        ("Mobile", "mobile_status"),
    )
    for label, attribute in status_attributes:
        status = getattr(member, attribute, discord.Status.offline)
        if status != discord.Status.offline:
            platforms.append(f"{label}: {STATUS_LABELS.get(status, str(status).title())}")

    return "\n".join(platforms) if platforms else "Unknown"
