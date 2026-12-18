import asyncio
import unittest
from types import SimpleNamespace

import discord
from discord.ext import commands

from cogs.youtube import Youtube


def contexto_com(**permissoes):
    # has_permissions() do discord.py 2.x lê ctx.guild e ctx.permissions
    return SimpleNamespace(
        guild=object(),
        permissions=discord.Permissions(**permissoes),
    )


class ComandosDeTesteDoYoutube(unittest.TestCase):
    """!testvideo e !testlive mencionam o cargo de notificação no canal de
    avisos; não podem ficar abertos para qualquer membro."""

    def verificar(self, comando, ctx):
        async def rodar():
            for check in comando.checks:
                await discord.utils.maybe_coroutine(check, ctx)

        asyncio.run(rodar())

    def test_membro_comum_e_bloqueado(self):
        for comando in (Youtube.testvideo, Youtube.testlive):
            with self.subTest(comando=comando.name):
                self.assertTrue(comando.checks)
                with self.assertRaises(commands.MissingPermissions):
                    self.verificar(comando, contexto_com())

    def test_gerenciar_servidor_e_permitido(self):
        for comando in (Youtube.testvideo, Youtube.testlive):
            with self.subTest(comando=comando.name):
                self.verificar(comando, contexto_com(manage_guild=True))


if __name__ == "__main__":
    unittest.main()
