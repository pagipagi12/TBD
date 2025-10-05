
import discord
from bot import bot
from .custom_logging import log_commands

@bot.tree.command(name="info", description="Información del bot")
async def info(interaction: discord.Interaction):
    description = (
        "Este bot solo te avisará cuando un jugador cambie su nombre, actualice su nivel de FC o se vaya de la región.\n"
        "Ya no gestiona códigos de regalo ni captchas.\n\n"
        "Para más información y ver el código fuente, visita el [GitHub repository](https://github.com/GFXSpeed/wos_mom_discord)."
    )
    await log_commands(interaction)
    await interaction.response.send_message(description)


