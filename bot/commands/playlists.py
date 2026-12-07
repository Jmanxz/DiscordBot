
import discord
import httpx

from discord import app_commands

API_URL = "http://127.0.0.1:8000"

playlist_group = app_commands.Group(
    name="playlist",
    description="Manage your saved music playlists"
)


@playlist_group.command(name="create", description="Create a playlist")
async def create_playlist(
    interaction: discord.Interaction,
    name: str
):
    payload = {
        "discord_id": str(interaction.user.id),
        "username": interaction.user.name,
        "name": name
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_URL}/playlists/",
            json=payload
        )

    if response.status_code == 201:
        playlist = response.json()

        await interaction.response.send_message(
            f"Created playlist **{playlist['name']}** "
            f"(ID: {playlist['id']})!"
        )
    else:
        await interaction.response.send_message(
            "Unable to create playlist. Please try again."
        )


@playlist_group.command(name="list", description="View all playlists")
async def list_playlists(interaction: discord.Interaction):

    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{API_URL}/playlists/"
        )

    if response.status_code != 200:
        await interaction.response.send_message(
            "Unable to retrieve playlists."
        )
        return

    playlists = response.json()

    if not playlists:
        await interaction.response.send_message(
            "There are currently no playlists."
        )
        return

    embed = discord.Embed(
        title="Music Playlists",
        color=discord.Color.blurple()
    )

    for playlist in playlists:
        embed.add_field(
            name=f"{playlist['name']} (ID: {playlist['id']})",
            value=f"Owner ID: {playlist['user_id']}",
            inline=False
        )

    await interaction.response.send_message(embed=embed)


@playlist_group.command(name="add", description="Add a track to a playlist")
async def add_track(
    interaction: discord.Interaction,
    playlist_id: int,
    title: str,
    artist: str,
    url: str
):
    payload = {
        "title": title,
        "artist": artist,
        "url": url
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_URL}/playlists/{playlist_id}/tracks",
            json=payload
        )

    if response.status_code == 201:
        await interaction.response.send_message(
            f"Added **{title}** to playlist ID {playlist_id}!"
        )
    else:
        await interaction.response.send_message(
            "Unable to add track. Check the playlist ID."
        )


@playlist_group.command(name="rename", description="Rename a playlist")
async def rename_playlist(
    interaction: discord.Interaction,
    playlist_id: int,
    new_name: str
):
    async with httpx.AsyncClient() as client:
        response = await client.put(
            f"{API_URL}/playlists/{playlist_id}",
            json={"name": new_name}
        )

    if response.status_code == 200:
        await interaction.response.send_message(
            f"Playlist renamed to **{new_name}**!"
        )
    else:
        await interaction.response.send_message(
            "Unable to rename playlist."
        )


@playlist_group.command(name="delete", description="Delete a playlist")
async def delete_playlist(
    interaction: discord.Interaction,
    playlist_id: int
):
    async with httpx.AsyncClient() as client:
        response = await client.delete(
            f"{API_URL}/playlists/{playlist_id}"
        )

    if response.status_code == 200:
        await interaction.response.send_message(
            f"Playlist {playlist_id} deleted successfully!"
        )
    else:
        await interaction.response.send_message(
            "Unable to delete playlist."
        )


def register_commands(tree: app_commands.CommandTree):
    tree.add_command(playlist_group)
